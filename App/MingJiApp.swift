import SwiftUI
import OSLog

@main struct MingJiApp: App {
    private let result = Result {
        do {
            return try HistoryStore()
        } catch {
            Logger(subsystem: "com.huangxianchao.mingji", category: "Content")
                .error("Could not load bundled history: \(String(describing: error), privacy: .public)")
            throw error
        }
    }
    var body: some Scene {
        WindowGroup {
            switch result {
            case .success(let store): RootView(store: store)
            case .failure: ContentUnavailableView("内容未能载入", systemImage: "book.closed", description: Text("本地资料读取失败，请重新安装应用。"))
            }
        }
    }
}
enum DetailRoute: Hashable {
    case personSection(String, PersonSection), relatives(String, FamilyGroup)
    case personEvents(String, MajorEventCategory)
    case person(String), family(String), connections(String), event(String), object(String), tomb(String), article(String), portrait(String)
    case dynastySequence(String), dynastyCollection(String), dynastyInterpretation(String)
    case yongzhengConstellation
    case dynasty(String), prehistorySite(String), zhouGuide, eraTopic(String), collectionCategory(String, String), search, about
}
struct RootView: View {
    let store: HistoryStore
    @State private var selectedDynasty: String
    @State private var selected: String
    @State private var tab = 0
    @State private var dynastyPath: [DetailRoute] = []
    @State private var familyPath: [DetailRoute] = []
    @State private var sequencePath: [DetailRoute] = []
    @State private var collectionPath: [DetailRoute] = []
    init(store: HistoryStore) {
        self.store = store
        let savedDynasty = UserDefaults.standard.string(forKey: "selectedDynasty") ?? "ming"
        let dynasty = store.dynasty(savedDynasty)?.selectable == true ? savedDynasty : "ming"
        _selectedDynasty = State(initialValue: dynasty)
        _selected = State(initialValue: store.defaultPerson(in: dynasty))
    }
    var body: some View {
        TabView(selection: $tab) {
            NavigationStack(path: $dynastyPath) {
                DynastyPage(store: store, selectedDynasty: $selectedDynasty, path: $dynastyPath)
                    .navigationDestination(for: DetailRoute.self) { RouteDestination(route: $0, store: store, path: $dynastyPath) }
            }.tabItem { Label("朝代", systemImage: "clock") }.tag(0)
            NavigationStack(path: $sequencePath) {
                SuccessionPage(store: store, dynastyID: selectedDynasty)
                    .navigationDestination(for: DetailRoute.self) { RouteDestination(route: $0, store: store, path: $sequencePath) }
            }.tabItem { Label("帝序", systemImage: "list.number") }.tag(1)
            NavigationStack(path: $familyPath) {
                FamilyPage(store: store, selected: $selected, path: $familyPath, isRoot: true, dynastyID: selectedDynasty)
                    .navigationDestination(for: DetailRoute.self) { RouteDestination(route: $0, store: store, path: $familyPath) }
            }.tabItem { Label("家族", systemImage: "point.3.connected.trianglepath.dotted") }.tag(2)
            NavigationStack(path: $collectionPath) {
                CollectionPage(store: store, dynastyID: selectedDynasty)
                    .navigationDestination(for: DetailRoute.self) { RouteDestination(route: $0, store: store, path: $collectionPath) }
            }.tabItem { Label("遗珍", systemImage: "building.columns") }.tag(3)
        }.tint(Theme.cinnabar).preferredColorScheme(.light)
            .onAppear {
                let arguments = ProcessInfo.processInfo.arguments
                if arguments.contains("--uitesting") {
                    // Keep UI tests independent while still allowing an explicit
                    // second launch without --uitesting to verify persistence.
                    let defaults = UserDefaults.standard
                    defaults.removeObject(forKey: "selectedDynasty")
                    let requested: String? = arguments.firstIndex(of: "--ui-dynasty").flatMap { index in
                        arguments.indices.contains(index + 1) ? arguments[index + 1] : nil
                    }
                    let dynasty = requested.flatMap { store.dynasty($0)?.selectable == true ? $0 : nil } ?? "ming"
                    selectedDynasty = dynasty; selected = store.defaultPerson(in: dynasty); tab = 0
                }
            }
            .onChange(of: selectedDynasty) { _, dynasty in
                UserDefaults.standard.set(dynasty, forKey: "selectedDynasty")
                selected = store.defaultPerson(in: dynasty)
                familyPath.removeAll(); sequencePath.removeAll(); collectionPath.removeAll()
            }
            .onChange(of: tab) { _, _ in
                NotificationCenter.default.post(name: .stopArticleNarration, object: nil)
            }
    }
}
struct DynastyPage: View {
    let store: HistoryStore
    @Binding var selectedDynasty: String
    @Binding var path: [DetailRoute]
    var body: some View {
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 0) {
                Text("中国历史")
                    .font(.system(.largeTitle, design: .serif).weight(.medium))
                    .foregroundStyle(Theme.ink)
                    .accessibilityAddTraits(.isHeader)
                    .padding(.bottom, 18)
                ForEach(store.content.dynasties ?? []) { dynasty in
                    DynastyRow(dynasty: dynasty, isSelected: dynasty.id == selectedDynasty) {
                        if dynasty.selectable { selectedDynasty = dynasty.id }
                        path.append(.dynasty(dynasty.id))
                    }
                    Rectangle().fill(Theme.line.opacity(0.5)).frame(height: 0.5)
                }
            }.padding(.horizontal, 24).padding(.top, 22).padding(.bottom, Theme.pageBottom)
        }.background(Theme.paper).foregroundStyle(Theme.text)
            .navigationTitle("史迹").navigationBarTitleDisplayMode(.inline).toolbarBackground(Theme.paper, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
            .toolbar {
                ToolbarItemGroup(placement: .topBarTrailing) {
                    GlobalSearchLink()
                    NavigationLink(value: DetailRoute.about) { Image(systemName: "info.circle") }.accessibilityLabel("阅读说明")
                }
            }
            .accessibilityIdentifier("dynastyPage")
    }
}
struct DynastyRow: View {
    let dynasty: Dynasty
    let isSelected: Bool
    @Environment(\.dynamicTypeSize) private var typeSize
    let action: () -> Void
    @State private var feedbackToken = 0
    var body: some View {
        Button {
            feedbackToken += 1
            action()
        } label: { row }
        .buttonStyle(DynastyRowPressStyle())
        .sensoryFeedback(.selection, trigger: feedbackToken)
        .accessibilityLabel("\(dynasty.name)，\(dynasty.years)，打开介绍")
        .accessibilityValue(isSelected ? "已选中" : "")
        .accessibilityAddTraits(isSelected ? [.isSelected] : [])
        .accessibilityIdentifier("dynasty_\(dynasty.id)")
    }
    private var row: some View {
        let layout = typeSize.isAccessibilitySize ? AnyLayout(VStackLayout(alignment: .leading, spacing: 8)) : AnyLayout(HStackLayout(alignment: .center, spacing: 16))
        return layout {
            Text(dynasty.name)
                .font(.system(.title3, design: .serif).weight(isSelected ? .semibold : .medium))
                .foregroundStyle(isSelected ? Theme.cinnabar : Theme.ink)
                .frame(maxWidth: .infinity, alignment: .leading)
            Text(dynasty.years).font(.caption.monospacedDigit())
                .foregroundStyle(isSelected ? Theme.cinnabar : Theme.muted)
                .multilineTextAlignment(typeSize.isAccessibilitySize ? .leading : .trailing)
                .fixedSize(horizontal: false, vertical: true)
        }
        .padding(.vertical, 17)
        .overlay(alignment: .leading) {
            if isSelected {
                Rectangle().fill(Theme.cinnabar).frame(width: 2, height: 20)
                    .offset(x: -10)
                    .accessibilityHidden(true)
            }
        }
        .animation(.easeOut(duration: 0.22), value: isSelected)
        .contentShape(Rectangle())
    }
}
private struct DynastyRowPressStyle: ButtonStyle {
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .scaleEffect(configuration.isPressed && !reduceMotion ? 0.985 : 1, anchor: .leading)
            .opacity(configuration.isPressed ? 0.68 : 1)
            .animation(reduceMotion ? nil : .easeOut(duration: 0.12), value: configuration.isPressed)
    }
}
struct RouteDestination: View {
    let route: DetailRoute
    let store: HistoryStore
    @Binding var path: [DetailRoute]
    var body: some View {
        switch route {
        case .dynastySequence(let id): SuccessionPage(store: store, dynastyID: id)
        case .dynastyCollection(let id): CollectionPage(store: store, dynastyID: id)
        case .dynasty(let id): DynastyDetailPage(store: store, dynastyID: id)
        case .dynastyInterpretation(let id):
            if let dynasty = store.dynasty(id), let profile = store.dynastyProfile(id) {
                DynastyInterpretationPage(store: store, dynasty: dynasty, profile: profile)
            }
        case .prehistorySite(let id): PrehistorySitePage(store: store, siteID: id)
        case .zhouGuide: ZhouGuidePage(store: store)
        case .eraTopic(let id): EraTopicPage(store: store, topicID: id)
        case .search: GlobalSearchPage(store: store)
        case .collectionCategory(let dynastyID, let id):
            if let category = CollectionCategory(rawValue: id) {
                CollectionCategoryPage(store: store, dynastyID: dynastyID, category: category)
            }
        case .person(let id): PersonPage(store: store, personID: id)
        case .personSection(let id, let section): PersonSectionPage(store: store, personID: id, section: section)
        case .personEvents(let id, let category): PersonSectionPage(store: store, personID: id, section: .events, initialEventCategory: category)
        case .relatives(let id, let group): FamilyMembersPage(store: store, personID: id, group: group)
        case .family(let id): LocalFamilyPage(store: store, initial: id, path: $path)
        case .yongzhengConstellation: FamilyConstellationPage(store: store)
        case .article(let id): ArticleReader(store: store, personID: id)
        case .portrait(let id): PortraitPage(store: store, personID: id)
        case .connections(let id): ConnectionsPage(store: store, personID: id)
        default: DetailScreen(route: route, store: store)
        }
    }
}
struct LocalFamilyPage: View {
    let store: HistoryStore
    @State private var selected: String
    @Binding var path: [DetailRoute]
    init(store: HistoryStore, initial: String, path: Binding<[DetailRoute]>) {
        self.store = store; _selected = State(initialValue: initial); _path = path
    }
    var body: some View { FamilyPage(store: store, selected: $selected, path: $path, isRoot: false, dynastyID: store.dynastyID(for: selected)) }
}
struct FamilyPage: View {
    let store: HistoryStore
    @Binding var selected: String
    @Binding var path: [DetailRoute]
    let isRoot: Bool
    let dynastyID: String
    @State private var trail: [String] = []
    @State private var edge: Edge = .trailing
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.dynamicTypeSize) private var typeSize
    var p: Person { store.person(selected) }
    func focus(_ id: String, from direction: Edge) {
        guard id != selected else { return }
        trail.append(selected); edge = direction
        withAnimation(reduceMotion ? nil : .easeInOut(duration: 0.24)) { selected = id }
    }
    func swipe(_ value: DragGesture.Value) {
        guard abs(value.translation.width) > 60, abs(value.translation.width) > abs(value.translation.height) * 1.8 else { return }
        let peers = (store.siblings(p) + [p]).sorted { ($0.birthOrder ?? 99) < ($1.birthOrder ?? 99) }
        guard let i = peers.firstIndex(where: { $0.id == selected }) else { return }
        let next = i + (value.translation.width < 0 ? 1 : -1)
        if peers.indices.contains(next) { focus(peers[next].id, from: value.translation.width < 0 ? .trailing : .leading) }
    }
    var body: some View {
        ScrollViewReader { proxy in
            ScrollView {
                VStack(alignment: .leading, spacing: 22) {
                    if (isRoot && dynastyID == "qing") || selected == FamilyConstellationPage.yongzheng {
                        NavigationRow(title: "雍正家族星图", subtitle: "亲属关系与皇位承继", symbol: "point.3.connected.trianglepath.dotted",
                                      route: .yongzhengConstellation, identifier: "yongzhengConstellation")
                    }
                    if let previous = trail.last {
                        Button {
                            _ = trail.popLast(); edge = .leading
                            withAnimation(reduceMotion ? nil : .easeInOut(duration: 0.24)) { selected = previous }
                        } label: { Label("返回 \(store.person(previous).name)", systemImage: "arrow.uturn.backward") }
                            .font(.subheadline).frame(minHeight: 44).accessibilityIdentifier("historyBack")
                    }
                    graph
                    if !store.siblings(p).isEmpty { siblings }
                }.padding(.horizontal, 24).padding(.top, 14).padding(.bottom, Theme.pageBottom)
                    .id("familyTop")
            }.background(Theme.paper).foregroundStyle(Theme.text)
                .onChange(of: selected) { _, _ in
                    withAnimation(reduceMotion ? nil : .easeInOut(duration: 0.24)) {
                        proxy.scrollTo("familyTop", anchor: .top)
                    }
                }
        }
            .navigationTitle(isRoot ? (store.dynastyName(dynastyID) + "家族") : "\(p.name)家族").navigationBarTitleDisplayMode(.inline).toolbarBackground(Theme.paper, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
            .toolbar {
                if isRoot { ToolbarItem(placement: .topBarTrailing) { GlobalSearchLink() } }
            }
            .toolbar { if isRoot { ToolbarItem(placement: .topBarTrailing) { NavigationLink(value: DetailRoute.about) { Image(systemName: "info.circle").font(.system(size: 17)) }.accessibilityLabel("阅读说明") } } }
    }
    var graph: some View {
        VStack(spacing: 0) {
            let parents = store.parents(selected)
            if !parents.isEmpty && !typeSize.isAccessibilitySize && parents.count <= 2 {
                familySectionHeading("祖先")
                HStack(alignment: .top, spacing: 12) {
                    ForEach(parents) { link in
                        node(store.person(link.to), label: store.parentLabel(link.kind), direction: .top)
                    }
                }
                BranchConnector(count: parents.count, upward: true).frame(height: 22)
            }
            hero.id(selected)
                .transition(reduceMotion ? .identity : .asymmetric(insertion: .move(edge: edge).combined(with: .opacity), removal: .opacity))
            if !parents.isEmpty && (typeSize.isAccessibilitySize || parents.count > 2) {
                VStack(spacing: 10) {
                    familySectionHeading("祖先")
                    ForEach(parents) { link in
                        node(store.person(link.to), label: store.parentLabel(link.kind), direction: .top)
                    }
                }.padding(.top, 16)
            }
            let spouses = store.spouses(selected)
            if !spouses.isEmpty {
                VStack(alignment: .leading, spacing: 4) {
                    familySectionHeading("配偶")
                    let columns = typeSize.isAccessibilitySize ? [GridItem(.flexible())] : [GridItem(.flexible(), spacing: 20), GridItem(.flexible())]
                    LazyVGrid(columns: columns, alignment: .leading, spacing: 14) {
                        ForEach(spouses) { person in
                            Button { focus(person.id, from: .trailing) } label: {
                                VStack(alignment: .leading, spacing: 5) {
                                    Text(person.name).font(.system(.headline, design: .serif)).foregroundStyle(Theme.ink)
                                    Text(person.call).font(.caption).foregroundStyle(Theme.muted)
                                }.frame(maxWidth: .infinity, minHeight: 44, alignment: .leading)
                                    .fixedSize(horizontal: false, vertical: true)
                                    .contentShape(Rectangle())
                            }
                            .buttonStyle(QuietRowStyle())
                            .accessibilityIdentifier("relative_\(person.id)")
                        }
                    }
                }.padding(.top, 16)
            }
            let children = store.children(selected)
            if !children.isEmpty {
                BranchConnector(count: 1, upward: false).frame(height: 18)
                HStack(alignment: .firstTextBaseline) {
                    familySectionHeading(store.childrenHeading(selected), count: children.count)
                    Spacer(minLength: 12)
                    NavigationLink(value: DetailRoute.relatives(selected, .children)) {
                        Text(store.hasNonBiologicalChildren(selected) ? "查看全部" : "查看排行").font(.caption).foregroundStyle(Theme.cinnabar).frame(minHeight: 44)
                    }
                    .buttonStyle(QuietRowStyle())
                    .accessibilityIdentifier("allChildren")
                }
                let columns = typeSize.isAccessibilitySize ? [GridItem(.flexible())] : [GridItem(.flexible(), spacing: 12), GridItem(.flexible())]
                LazyVGrid(columns: columns, alignment: .leading, spacing: 12) {
                    ForEach(children) { child in childNode(child) }
                }
                if children.contains(where: { $0.birthOrderNote != nil }) {
                    Text("齿序是宗谱所列排行，并不等于所有子女的出生先后；部分早殇皇子未列齿序。")
                        .font(.caption).foregroundStyle(Theme.muted).lineSpacing(4)
                        .frame(maxWidth: .infinity, alignment: .leading).padding(.top, 14)
                        .accessibilityIdentifier("childOrderExplanation")
                }
            }
        }.accessibilityElement(children: .contain)
    }
    func familySectionHeading(_ title: String, count: Int? = nil) -> some View {
        HStack(alignment: .firstTextBaseline, spacing: 8) {
            Text(title)
                .font(.system(.headline, design: .serif))
                .foregroundStyle(Theme.ink)
                .accessibilityAddTraits(.isHeader)
            if let count {
                Text("\(count)位").font(.caption.monospacedDigit()).foregroundStyle(Theme.muted)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(.bottom, 6)
    }
    func childNode(_ person: Person) -> some View {
        Button { focus(person.id, from: .bottom) } label: {
            VStack(alignment: .leading, spacing: 5) {
                Text(store.childLabel(person, of: selected)).font(.caption2).foregroundStyle(Theme.cinnabar)
                Text(person.name.replacingOccurrences(of: "爱新觉罗·", with: ""))
                    .font(.system(.headline, design: .serif)).foregroundStyle(Theme.ink)
                Text(person.call).font(.caption2).foregroundStyle(Theme.muted).lineLimit(1)
            }
            .frame(maxWidth: .infinity, minHeight: 62, alignment: .leading)
            .padding(.horizontal, 12).padding(.vertical, 10)
            .background(.white.opacity(0.48))
            .overlay { Rectangle().stroke(Theme.line.opacity(0.42), lineWidth: 0.5) }
        }
        .buttonStyle(QuietRowStyle())
        .accessibilityIdentifier("relative_\(person.id)")
        .accessibilityLabel("\(store.childLabel(person, of: selected))，\(person.name)，切换人物")
    }
    var hero: some View {
        Group {
            if store.image(selected) == nil {
                VStack(alignment: .leading, spacing: 14) { Text(p.name).font(.system(.title, design: .serif)); heroDetails }
            } else if typeSize.isAccessibilitySize {
                VStack(alignment: .leading, spacing: 16) {
                    HStack(alignment: .top, spacing: 16) { LocalImage(name: store.image(selected), compact: true).frame(width: 72, height: 100); Text(p.name).font(.system(.title, design: .serif)) }
                    heroDetails
                }
            } else {
                HStack(alignment: .center, spacing: 20) {
                    LocalImage(name: store.image(selected)).frame(width: 94, height: 128)
                    VStack(alignment: .leading, spacing: 10) { Text(p.name).font(.system(.title, design: .serif)); heroDetails }.frame(maxWidth: .infinity, alignment: .leading)
                }
            }
        }.padding(16).frame(maxWidth: .infinity, alignment: .leading).background(Theme.ink, in: RoundedRectangle(cornerRadius: 8)).foregroundStyle(Theme.paper)
            .contentShape(Rectangle())
            .onTapGesture { path.append(.person(selected)) }
            .simultaneousGesture(DragGesture(minimumDistance: 20).onEnded(swipe))
            .accessibilityElement(children: .ignore).accessibilityLabel("\(p.name)，\(p.call)，\(store.portrait(selected)?.displayLabel ?? "")，展开人物")
            .accessibilityAddTraits(.isButton).accessibilityAction { path.append(.person(selected)) }.accessibilityIdentifier("personHero")
    }
    var heroDetails: some View {
        VStack(alignment: .leading, spacing: 7) {
            Text(p.call).font(.subheadline)
            if let label = store.portrait(selected)?.displayLabel { Text(label).font(.caption).foregroundStyle(Theme.paper.opacity(0.85)) }
            if p.kind == "皇帝" { Text("在位 \(p.reign)").font(.caption).monospacedDigit() }
            else { Text(p.kind).font(.caption) }
        }
    }
    func node(_ person: Person, label: String, direction: Edge) -> some View {
        Button { focus(person.id, from: direction) } label: {
            VStack(alignment: .leading, spacing: 6) {
                Text(label).font(.caption).foregroundStyle(Theme.muted)
                Text(person.name).font(.system(.headline, design: .serif)).foregroundStyle(Theme.ink)
                if !typeSize.isAccessibilitySize && !person.call.contains(label) && !person.call.contains("母亲") && !person.call.contains("父亲") { Text(person.call).font(.caption2).foregroundStyle(Theme.muted) }
            }.frame(maxWidth: .infinity, minHeight: 56, alignment: .leading).padding(12).background(.white.opacity(0.55))
        }.buttonStyle(QuietRowStyle()).accessibilityIdentifier("relative_\(person.id)").accessibilityLabel("\(label)，\(person.name)，切换人物")
    }
    var siblings: some View {
        VStack(alignment: .leading, spacing: 10) {
            familySectionHeading("同辈")
            if typeSize.isAccessibilitySize {
                NavigationLink(value: DetailRoute.relatives(selected, .siblings)) {
                    Text("查看\(store.siblings(p).count)位同辈")
                        .font(.headline).foregroundStyle(Theme.ink)
                        .frame(maxWidth: .infinity, minHeight: 44, alignment: .leading)
                }.buttonStyle(QuietRowStyle()).accessibilityIdentifier("allSiblings")
            } else {
                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: 14) {
                        ForEach(store.siblings(p)) { person in
                            Button { focus(person.id, from: .trailing) } label: {
                                HStack(spacing: 8) { Text(store.siblingLabel(person, relativeTo: p)).foregroundStyle(Theme.muted); Text(person.name) }.font(.subheadline).padding(.horizontal, 14).frame(minHeight: 48).background(.white.opacity(0.5))
                            }.buttonStyle(QuietRowStyle()).accessibilityIdentifier("relative_\(person.id)")
                        }
                    }
                }
            }
        }
    }
}
struct BranchConnector: View {
    let count: Int
    let upward: Bool
    var body: some View {
        GeometryReader { g in
            Path { path in
                let mid = g.size.width / 2, height = g.size.height, branchY = height / 2
                let stemY: CGFloat = upward ? height : 0
                let endY: CGFloat = upward ? 0 : height
                path.move(to: CGPoint(x: mid, y: stemY)); path.addLine(to: CGPoint(x: mid, y: branchY))
                for i in 0..<max(1, count) {
                    let x = g.size.width * (CGFloat(i) + 0.5) / CGFloat(max(1, count))
                    path.move(to: CGPoint(x: mid, y: branchY)); path.addLine(to: CGPoint(x: x, y: branchY)); path.addLine(to: CGPoint(x: x, y: endY))
                }
            }.stroke(Theme.line, lineWidth: 1)
        }.accessibilityHidden(true)
    }
}
func sectionTitle(_ title: String) -> some View { Text(title).font(.system(.title3, design: .serif).weight(.medium)).foregroundStyle(Theme.ink).padding(.bottom, 8) }
struct EventRow: View {
    let event: HistoryEvent
    var isPeriodContext = false

    var body: some View {
        NavigationLink(value: DetailRoute.event(event.id)) {
            VStack(alignment: .leading, spacing: 5) {
                Text(event.year).font(.caption).foregroundStyle(Theme.cinnabar)
                Text(event.title).font(.body).foregroundStyle(Theme.text)
                if isPeriodContext {
                    Text("同期背景")
                        .font(.caption)
                        .foregroundStyle(Theme.muted)
                        .accessibilityIdentifier("periodContext_\(event.id)")
                }
            }
            .frame(maxWidth: .infinity, minHeight: 44, alignment: .leading)
            .padding(.vertical, 9)
            .contentShape(Rectangle())
        }
        .buttonStyle(QuietRowStyle())
        .overlay(alignment: .bottom) { Rectangle().fill(Theme.line.opacity(0.35)).frame(height: 0.5) }
        .accessibilityIdentifier("event_\(event.id)")
    }
}
struct SuccessionPage: View {
    let store: HistoryStore
    let dynastyID: String
    @Environment(\.dynamicTypeSize) private var typeSize
    @State private var showsSequenceContext = false
    var items: [Succession] { store.sequence(in: dynastyID) }
    private var groups: [SuccessionGroup] {
        guard dynastyID == "ming" || dynastyID == "zhou" || dynastyID == "three_kingdoms" || dynastyID == "jin" || dynastyID == "northern_southern" || dynastyID == "five_dynasties" || dynastyID == "song_liao_xia_jin" else {
            return [SuccessionGroup(id: dynastyID, title: nil, items: items)]
        }
        let order: [String]
        if dynastyID == "ming" {
            order = ["北京明廷", "南明政权"]
        } else if dynastyID == "zhou" {
            order = ["西周", "东周"]
        } else if dynastyID == "jin" {
            order = ["西晋", "东晋"]
        } else if dynastyID == "northern_southern" {
            order = ["南朝宋", "南齐", "梁", "陈", "北魏", "东魏", "西魏", "北齐", "北周"]
        } else if dynastyID == "five_dynasties" {
            order = ["中原五代", "吴", "南唐", "荆南", "闽", "楚", "前蜀", "后蜀", "吴越", "南汉", "北汉"]
        } else if dynastyID == "song_liao_xia_jin" {
            order = ["北宋", "南宋", "辽", "西夏", "金"]
        } else {
            order = ["曹魏", "蜀汉", "孙吴"]
        }
        return order.compactMap { polity in
            let members = items.filter { $0.polity == polity }
            return members.isEmpty ? nil : SuccessionGroup(id: polity, title: polity, items: members)
        }
    }
    var body: some View {
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 0) {
                ForEach(groups) { group in
                    if let title = group.title {
                        Text(title)
                            .font(.system(.title2, design: .serif).weight(.semibold))
                            .foregroundStyle(Theme.ink)
                            .padding(.top, group.id == groups.first?.id ? 2 : 30)
                            .padding(.bottom, 6)
                            .accessibilityIdentifier("successionGroup_\(group.id)")
                    }
                    ForEach(group.items) { item in
                        let p = store.person(item.person)
                        NavigationLink(value: DetailRoute.family(p.id)) {
                            SuccessionRow(
                                person: p,
                                item: item,
                                imageName: store.image(p.id),
                                hidesPortrait: typeSize.isAccessibilitySize || store.image(p.id) == nil
                            )
                        }.buttonStyle(QuietRowStyle()).accessibilityIdentifier("succession_\(item.id)")
                        Rectangle().fill(Theme.line.opacity(0.4)).frame(height: 0.5)
                    }
                }
                Text(successionNote)
                    .font(.caption).foregroundStyle(Theme.muted).padding(.top, 22).fixedSize(horizontal: false, vertical: true)
                    .accessibilityIdentifier("successionEndNote")
            }.padding(24).padding(.bottom, Theme.pageBottomAfterStandardPadding)
        }.background(Theme.paper).foregroundStyle(Theme.text).navigationTitle(store.dynastyName(dynastyID) + "帝序").navigationBarTitleDisplayMode(.inline).toolbarBackground(Theme.paper, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
            .toolbar {
                ToolbarItemGroup(placement: .topBarTrailing) {
                    GlobalSearchLink()
                    Button { showsSequenceContext = true } label: { Image(systemName: "info.circle") }
                        .accessibilityLabel("帝序说明")
                }
            }
            .sheet(isPresented: $showsSequenceContext) {
                NavigationStack {
                    ScrollView {
                        Text(store.sequenceIntroduction(dynastyID))
                            .lineSpacing(6)
                            .frame(maxWidth: .infinity, alignment: .leading)
                            .padding(24)
                    }
                    .background(Theme.paper)
                    .navigationTitle("帝序说明")
                    .navigationBarTitleDisplayMode(.inline)
                    .toolbar {
                        ToolbarItem(placement: .confirmationAction) {
                            Button("完成") { showsSequenceContext = false }
                        }
                    }
                }
                .presentationDetents([.medium, .large])
            }
            .accessibilityIdentifier("successionPage_\(dynastyID)")
            .id(dynastyID)
    }

    private var successionNote: String {
        switch dynastyID {
        case "xia":
            return "夏代十七王来自传世王表，不表示每位王都已由考古逐一证实。二里头遗址展现了早期国家和都邑，但尚无可直接对应禹、启、少康、桀等王名的同时代文字；列表不配置未经证实的个人公历年。"
        case "shang":
            return "帝序采用商王称谓；列表中的“年代待考”表示现有证据不足以给出个人精确公历，并非内容缺失。盘庚以后可由殷墟甲骨和考古分期提供更多同时代证据，仍不把学术推算写成确定纪年。"
        case "zhou":
            return "周代君主称王，当时没有后世皇帝、庙号和年号制度。西周前期王年依据断代研究重建；共和行政另列为政治事件，不虚构为周王。东周帝序表示王室名位，不代表周王持续控制列国。"
        case "qin":
            return "秦始皇称帝前已为秦王；子婴在前207年即位后使用秦王称号，未列入皇帝序列。公元前年份由数值较大者向较小者推进。"
        case "han":
            return "前、后少帝确曾即位，但通行名讳见于较晚材料；这里采用称号。公元9—25年的新朝与群雄战争使汉统中断，不用一条连续帝序掩盖。"
        case "sui":
            return "617年以后长安、江都与洛阳的隋室名义相互重叠。618年是唐朝建立的常用断代点；杨侗的洛阳政权延续至619年，不据此把各地政权误写成全国同步交接。"
        case "three_kingdoms":
            return "曹魏帝序始于220年，蜀汉始于221年，孙吴从229年称帝算起。三个分组互相重叠；曹魏于265年末禅晋，蜀汉263年灭亡，孙吴280年降晋。"
        case "jin":
            return "西晋帝序止于316年长安陷落；司马睿317年在建康称晋王、318年称帝。东晋与北方十六国并存，帝序只表示晋廷内部继承，不代表全国统一。"
        case "northern_southern":
            return "南朝四代与北朝各政权长期并行。梁末萧栋、萧渊明等短期在位者，以及北魏末元恭、元朗等并立者均按史料列出；元氏女婴的帝号存在争议，另见人物与河阴之变。"
        case "five_dynasties":
            return "五代只指中原先后更替的后梁、后唐、后晋、后汉、后周；同一时期各地政权并非附属年表。闽国王延政与福州政权一度并立，相关短期统治者也保留。"
        case "song_liao_xia_jin":
            return "五条帝序在时间上长期重叠。辽、西夏与金各有自身的继承、官制和社会历史；宋辽、宋夏、宋金关系中的岁币、岁赐、战争和称谓按具体条约分别说明。"
        case "ming":
            return "1368—1644是北京明廷的通行断代。1644年以后，弘光、隆武、绍武和永历政权在南方先后或并立，永历延续至1662年；鲁王朱以海使用监国名义，另列人物而不改称皇帝。这里保留重叠，不把多地政权拼成一条无缝交接。"
        case "qing":
            return "努尔哈赤生前为后金大汗；1636年皇太极改国号为清。公历年概括实际统治，摄政与太上皇掌权另在人物和事件中说明。"
        default:
            return "公历年概括实际在位；同年交接不表示全年同时在位。年号起讫与实际在位年份分别列示。"
        }
    }
}

private struct SuccessionGroup: Identifiable {
    let id: String
    let title: String?
    let items: [Succession]
}

private struct SuccessionRow: View {
    let person: Person
    let item: Succession
    let imageName: String?
    let hidesPortrait: Bool

    var body: some View {
        HStack(alignment: .top, spacing: 16) {
            if !hidesPortrait {
                LocalImage(name: imageName, compact: true)
                    .frame(width: 62, height: 82)
                    .background(.white.opacity(0.34))
                    .clipShape(Rectangle())
                    .overlay { Rectangle().stroke(Theme.line.opacity(0.54), lineWidth: 0.5) }
                    .accessibilityHidden(true)
            }

            VStack(alignment: .leading, spacing: 6) {
                Text(person.name)
                    .font(.system(.title3, design: .serif).weight(.semibold))
                    .foregroundStyle(Theme.ink)
                    .fixedSize(horizontal: false, vertical: true)
                ViewThatFits(in: .horizontal) {
                    HStack(alignment: .firstTextBaseline, spacing: 12) {
                        reignDetails
                    }
                    .fixedSize(horizontal: true, vertical: false)
                    VStack(alignment: .leading, spacing: 4) { reignDetails }
                }
                ViewThatFits(in: .horizontal) {
                    HStack(alignment: .firstTextBaseline, spacing: 12) { secondaryDetails }
                        .fixedSize(horizontal: true, vertical: false)
                    VStack(alignment: .leading, spacing: 4) { secondaryDetails }
                }
                .font(.caption)
                .foregroundStyle(Theme.muted)
            }
            .frame(maxWidth: .infinity, minHeight: hidesPortrait ? 84 : 82, alignment: .topLeading)
        }
        .padding(.vertical, 16)
        .contentShape(Rectangle())
        .accessibilityElement(children: .contain)
    }

    @ViewBuilder private var reignDetails: some View {
        if !eraName.isEmpty {
            Text(["夏后氏传统王序", "西周", "东周"].contains(item.polity) ? eraName : (eraName == "无年号" ? "未使用年号" : "年号 \(eraName)"))
                .font(.subheadline.weight(.medium))
                .foregroundStyle(Theme.cinnabar)
                .accessibilityIdentifier("successionEra_\(item.id)")
        }
        Text(item.polity == "夏后氏传统王序" ? "个人王年不详" : "在位 \(item.years)")
            .font(.subheadline.monospacedDigit())
            .foregroundStyle(Theme.ink)
            .accessibilityIdentifier("successionReign_\(item.id)")
    }

    @ViewBuilder private var secondaryDetails: some View {
        Text(transitionText)
        if !person.temple.isEmpty {
            Text(["无", "无庙号"].contains(person.temple) ? "无庙号" : "庙号 \(person.temple)")
                .accessibilityIdentifier("successionTemple_\(item.id)")
        }
    }

    private var eraName: String {
        if let label = item.eraLabel { return label }
        if person.id == "qizhen" { return item.id == "7" ? "天顺" : "正统" }
        return person.era.split(separator: " ").first.map(String.init) ?? person.era
    }

    private var transitionText: String {
        switch item.transition {
        case "开创后金": return "开创后金"
        case "父 → 子": return "父子相承"
        case "父 → 子 · 受禅即位": return "父子相承，受禅即位"
        case "祖父 → 孙": return "祖孙相承"
        case "侄 → 叔 · 靖难夺位": return "靖难夺位"
        case "父 → 子 · 首次在位": return "父子相承，首次在位"
        case "兄 → 弟 · 土木之变后": return "土木之变后入继"
        case "弟 → 兄 · 夺门复位": return "夺门复位"
        case "兄 → 弟": return "兄弟相继"
        case "堂兄 → 堂弟": return "旁支入继"
        case "堂兄 → 堂弟 · 嗣子入继": return "堂弟以嗣子入继"
        case "叔 → 侄 · 兼祧入继": return "侄辈兼祧入继"
        default:
            return item.transition
                .replacingOccurrences(of: " → ", with: "至")
                .replacingOccurrences(of: " · ", with: "，")
        }
    }
}
struct CollectionPage: View {
    let store: HistoryStore
    let dynastyID: String

    private var categories: [CollectionCategory] {
        CollectionCategory.allCases.filter { $0 == .tombs ? !store.tombs(in: dynastyID).isEmpty : !artifacts(for: $0).isEmpty }
    }
    @Environment(\.dynamicTypeSize) private var typeSize
    private var featuredArtifact: Artifact? {
        let selected = ["ming": "porcelain", "tang": "v259_obj_oxen", "song_liao_xia_jin": "v349_obj_portrait"]
        guard let featuredID = selected[dynastyID] else { return nil }
        return store.objects(in: dynastyID).first { $0.id == featuredID && $0.image != nil }
    }

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 0) {
                if let artifact = featuredArtifact {
                    NavigationLink(value: DetailRoute.object(artifact.id)) {
                        let layout = typeSize.isAccessibilitySize
                            ? AnyLayout(VStackLayout(alignment: .leading, spacing: 12))
                            : AnyLayout(HStackLayout(spacing: 18))
                        layout {
                            LocalImage(name: artifact.image)
                                .frame(width: 98, height: 112)
                                .accessibilityHidden(true)
                            VStack(alignment: .leading, spacing: 6) {
                                Text(artifact.title)
                                    .font(.system(.title2, design: .serif).weight(.medium))
                                    .foregroundStyle(Theme.ink)
                                Text(artifact.subtitle)
                                    .font(.subheadline)
                                    .foregroundStyle(Theme.muted)
                            }
                            .frame(maxWidth: .infinity, alignment: .leading)
                        }
                        .padding(.vertical, 14)
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(QuietRowStyle())
                    .accessibilityIdentifier("collectionFeatured")
                    Rectangle().fill(Theme.line.opacity(0.65)).frame(height: 0.5)
                        .padding(.top, 12)
                }
                ForEach(categories) { category in
                    NavigationLink(value: DetailRoute.collectionCategory(dynastyID, category.rawValue)) {
                        HStack(alignment: .firstTextBaseline, spacing: 12) {
                            Text(category.title)
                                .font(.system(.title2, design: .serif).weight(.medium))
                                .foregroundStyle(Theme.ink)
                            Spacer(minLength: 8)
                            Text("\(itemCount(for: category))项")
                                .font(.subheadline.monospacedDigit())
                                .foregroundStyle(Theme.muted)
                                .fixedSize()
                                .accessibilityIdentifier("collectionCount_\(category.rawValue)")
                        }
                        .frame(minHeight: 64)
                        .padding(.vertical, 4)
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(QuietRowStyle()).accessibilityIdentifier("collectionCategory_\(category.rawValue)")
                    Rectangle().fill(Theme.line.opacity(0.4)).frame(height: 0.5)
                }
            }.padding(.horizontal, 24).padding(.top, 24).padding(.bottom, Theme.pageBottom)
        }
        .background(Theme.paper).foregroundStyle(Theme.text)
        .navigationTitle(store.dynastyName(dynastyID) + "遗珍").navigationBarTitleDisplayMode(.inline).toolbarBackground(Theme.paper, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
        .toolbar { ToolbarItem(placement: .topBarTrailing) { GlobalSearchLink() } }
        .accessibilityIdentifier("collectionPage_\(dynastyID)")
    }

    private func artifacts(for category: CollectionCategory) -> [Artifact] {
        store.objects(in: dynastyID).filter { $0.collectionCategory == category }
    }
    private func itemCount(for category: CollectionCategory) -> Int {
        category == .tombs ? store.tombs(in: dynastyID).count : artifacts(for: category).count
    }
}

enum CollectionCategory: String, CaseIterable, Identifiable {
    case ideas, objects, texts, architecture, tombs, topics
    var id: String { rawValue }
    var title: String {
        switch self { case .ideas: return "思想与变革"; case .objects: return "器物"; case .texts: return "典籍文书"; case .architecture: return "建筑与纪念"; case .tombs: return "帝王陵寝"; case .topics: return "历史专题" }
    }
    var detailNoteTitle: String {
        switch self { case .ideas: return "理解线索"; case .texts, .topics: return "阅读线索"; default: return "观看提示" }
    }
}

private struct CollectionCategoryPage: View {
    let store: HistoryStore
    let dynastyID: String
    let category: CollectionCategory
    @Environment(\.dynamicTypeSize) private var typeSize
    private var artifacts: [Artifact] {
        store.objects(in: dynastyID).filter { $0.collectionCategory == category }
    }
    private func areaOrder(for tombs: [Tomb]) -> [String] {
        let preferred = dynastyID == "qing" ? ["沈阳 · 盛京三陵", "河北 · 清东陵", "河北 · 清西陵", "特殊安葬"] : ["南京 · 明孝陵", "北京 · 明十三陵", "北京 · 景泰陵", "尚无定论"]
        let actual = tombs.map(\.area)
        return (preferred + actual).reduce(into: [String]()) { result, area in
            if actual.contains(area) && !result.contains(area) { result.append(area) }
        }
    }
    private func areaParts(_ area: String) -> (place: String?, name: String) {
        let parts = area.components(separatedBy: " · ")
        return parts.count == 2 ? (parts[0], parts[1]) : (nil, area)
    }
    private func reignName(_ person: Person) -> String {
        if let label = store.sequence(in: dynastyID).first(where: { $0.person == person.id })?.eraLabel,
           !label.isEmpty {
            return label
        }
        return person.call.replacingOccurrences(of: "皇帝", with: "")
    }
    private func shortName(_ person: Person) -> String {
        person.name.replacingOccurrences(of: "爱新觉罗·", with: "")
    }
    var body: some View {
        ScrollView { if category == .tombs { tombList } else { artifactList } }
            .background(Theme.paper).foregroundStyle(Theme.text)
            .navigationTitle(category.title).navigationBarTitleDisplayMode(.inline).toolbarBackground(Theme.paper, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
            .accessibilityIdentifier("collectionCategoryPage_\(category.rawValue)")
    }
    private var artifactList: some View {
        LazyVStack(alignment: .leading, spacing: 0) {
            ForEach(artifacts) { object in
                NavigationLink(value: DetailRoute.object(object.id)) {
                    HStack(alignment: .center, spacing: 15) {
                        if let image = object.image, !typeSize.isAccessibilitySize {
                            LocalImage(name: image)
                                .frame(width: 68, height: 80)
                                .background(.white.opacity(0.34))
                                .clipShape(Rectangle())
                                .overlay { Rectangle().stroke(Theme.line.opacity(0.5), lineWidth: 0.5) }
                                .accessibilityHidden(true)
                        }
                        VStack(alignment: .leading, spacing: 6) {
                            Text(object.title).font(.system(.headline, design: .serif)).foregroundStyle(Theme.ink)
                            Text(object.subtitle).font(.subheadline).foregroundStyle(Theme.muted).lineLimit(2)
                        }.frame(maxWidth: .infinity, alignment: .leading)
                    }.padding(.vertical, 17).contentShape(Rectangle())
                }
                .buttonStyle(QuietRowStyle()).accessibilityIdentifier("artifact_\(object.id)")
                Rectangle().fill(Theme.line.opacity(0.48)).frame(height: 0.5)
            }
        }.padding(.horizontal, 24).padding(.top, 10).padding(.bottom, Theme.pageBottom)
    }
    private var tombList: some View {
        let tombs = store.tombs(in: dynastyID)
        let grouped = Dictionary(grouping: tombs, by: \.area)
        return VStack(alignment: .leading, spacing: 42) {
            ForEach(areaOrder(for: tombs), id: \.self) { area in
                let tombs = grouped[area, default: []]
                let heading = areaParts(area)
                if !tombs.isEmpty {
                    VStack(alignment: .leading, spacing: 0) {
                        VStack(alignment: .leading, spacing: 4) {
                            if let place = heading.place {
                                Text(place).font(.caption.weight(.medium)).foregroundStyle(Theme.cinnabar)
                            }
                            Text(heading.name)
                                .font(.system(.title2, design: .serif).weight(.medium))
                                .foregroundStyle(Theme.ink)
                        }
                        .padding(.bottom, 10)
                        ForEach(tombs) { tomb in
                            let person = store.person(tomb.person)
                            NavigationLink(value: DetailRoute.tomb(tomb.id)) {
                                Group {
                                    if typeSize.isAccessibilitySize {
                                        VStack(alignment: .leading, spacing: 7) {
                                            Text(tomb.title)
                                                .font(.system(.title3, design: .serif).weight(.semibold))
                                                .foregroundStyle(Theme.ink)
                                            Text("\(shortName(person))，\(reignName(person))")
                                                .font(.caption).foregroundStyle(Theme.muted)
                                        }
                                    } else {
                                        HStack(alignment: .firstTextBaseline, spacing: 18) {
                                            Text(tomb.title)
                                                .font(.system(.title3, design: .serif).weight(.semibold))
                                                .foregroundStyle(Theme.ink)
                                            Spacer(minLength: 10)
                                            VStack(alignment: .trailing, spacing: 3) {
                                                Text(shortName(person)).font(.subheadline).foregroundStyle(Theme.text)
                                                Text(reignName(person)).font(.caption).foregroundStyle(Theme.muted)
                                            }
                                        }
                                    }
                                }
                                .frame(maxWidth: .infinity, minHeight: 54, alignment: .leading)
                                .padding(.vertical, 10)
                                .contentShape(Rectangle())
                            }
                            .buttonStyle(QuietRowStyle()).accessibilityIdentifier(tomb.id)
                            Rectangle().fill(Theme.line.opacity(0.42)).frame(height: 0.5)
                        }
                    }
                }
            }
        }.padding(.horizontal, 24).padding(.top, 24).padding(.bottom, Theme.pageBottom)
    }
}
