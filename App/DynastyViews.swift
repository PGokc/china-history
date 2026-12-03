import SwiftUI
import MapKit

struct DynastyDetailPage: View {
    let store: HistoryStore
    let dynastyID: String

    var body: some View {
        if dynastyID == "prehistory" {
            PrehistoryPage(store: store)
        } else if let dynasty = store.dynasty(dynastyID), let profile = store.dynastyProfile(dynastyID) {
            ScrollView {
                VStack(alignment: .leading, spacing: 28) {
                    VStack(alignment: .leading, spacing: 9) {
                        Text(dynasty.years).font(.caption.monospacedDigit()).foregroundStyle(Theme.cinnabar)
                        Text(dynasty.name).font(.system(size: 39, weight: .medium, design: .serif)).foregroundStyle(Theme.ink)
                        Text(profile.subtitle).font(.title3).foregroundStyle(Theme.text).lineSpacing(4)
                    }
                    DynastyOverviewBlock(title: "朝代总览", text: profile.overview)
                    if let map = store.territoryMap(dynastyID) {
                        TerritoryMapCard(store: store, map: map)
                    }
                    if dynastyID == "zhou", let guide = store.zhouGuide {
                        ZhouGuideEntry(guide: guide)
                    }
                    DynastyInterpretationEntry(dynasty: dynasty, profile: profile)
                }.padding(.horizontal, 24).padding(.top, 22).padding(.bottom, Theme.pageBottom)
            }
            .background(Theme.paper)
            .navigationTitle(dynasty.name + "概览")
            .navigationBarTitleDisplayMode(.inline).toolbarBackground(Theme.paper, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
            .accessibilityIdentifier("dynastyDetail_\(dynastyID)")
        } else {
            ContentUnavailableView("尚无朝代介绍", systemImage: "book.closed")
        }
    }
}

private extension Dynasty {
    var interpretationTitle: String {
        name.count == 1 ? "理解\(name)代" : "理解\(name)"
    }
}

private struct DynastyInterpretationEntry: View {
    let dynasty: Dynasty
    let profile: DynastyProfile

    var body: some View {
        NavigationLink(value: DetailRoute.dynastyInterpretation(dynasty.id)) {
            VStack(alignment: .leading, spacing: 8) {
                Text(dynasty.interpretationTitle)
                    .font(.system(.title2, design: .serif).weight(.medium)).foregroundStyle(Theme.ink)
                Text(profile.sections.map(\.title).prefix(3).joined(separator: "、"))
                    .font(.subheadline).foregroundStyle(Theme.text).lineSpacing(4)
                Text("\(profile.sections.count)个问题　专题导读")
                    .font(.caption).foregroundStyle(Theme.cinnabar)
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding(.vertical, 19)
            .overlay(alignment: .top) { Rectangle().fill(Theme.line.opacity(0.55)).frame(height: 0.5) }
            .overlay(alignment: .bottom) { Rectangle().fill(Theme.line.opacity(0.55)).frame(height: 0.5) }
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("dynastyInterpretation_\(dynasty.id)")
    }
}

private enum DynastyContentsDestination: Hashable {
    case chapter(String)
    case sources
}

struct DynastyInterpretationPage: View {
    let store: HistoryStore
    let dynasty: Dynasty
    let profile: DynastyProfile

    @State private var showsContents = false
    @State private var contentsDestination: DynastyContentsDestination?

    private var usesSearchableContents: Bool { profile.sections.count > 12 }

    var body: some View {
        ScrollViewReader { proxy in
            ScrollView {
                VStack(alignment: .leading, spacing: 28) {
                    VStack(alignment: .leading, spacing: 9) {
                        Text("时代专题")
                            .font(.caption.weight(.medium)).foregroundStyle(Theme.cinnabar)
                        Text(dynasty.interpretationTitle)
                            .font(.system(size: 36, weight: .medium, design: .serif)).foregroundStyle(Theme.ink)
                        Text(profile.subtitle)
                            .font(.title3).foregroundStyle(Theme.text).lineSpacing(4)
                    }
                    VStack(alignment: .leading, spacing: 0) {
                        ForEach(profile.sections) { section in
                            VStack(alignment: .leading, spacing: 10) {
                                Text(section.title)
                                    .font(.system(.title3, design: .serif).weight(.medium)).foregroundStyle(Theme.ink)
                                    .accessibilityIdentifier("dynastyInterpretationSection_\(section.id)")
                                Text(section.text)
                                    .font(.body).foregroundStyle(Theme.text).lineSpacing(7)
                                ForEach(section.readings ?? [], id: \.self) { id in
                                    if let reading = store.content.objects.first(where: { $0.id == id }) {
                                        NavigationLink(value: DetailRoute.object(id)) {
                                            Text(reading.title)
                                                .font(.subheadline.weight(.medium))
                                                .foregroundStyle(Theme.cinnabar)
                                                .fixedSize(horizontal: false, vertical: true)
                                                .frame(maxWidth: .infinity, minHeight: 44, alignment: .leading)
                                                .contentShape(Rectangle())
                                        }
                                        .buttonStyle(QuietRowStyle())
                                        .accessibilityIdentifier("dynastyReading_\(id)")
                                    }
                                }
                            }
                            .padding(.vertical, 20)
                            .id(DynastyContentsDestination.chapter(section.id))
                            if section.id != profile.sections.last?.id {
                                Divider().overlay(Theme.line.opacity(0.55))
                            }
                        }
                    }
                    SourcesView(store: store, ids: profile.sources)
                        .id(DynastyContentsDestination.sources)
                }
                .padding(.horizontal, 24).padding(.top, 22).padding(.bottom, Theme.pageBottom)
            }
            .toolbar {
                if profile.sections.count > 1 {
                    ToolbarItem(placement: .topBarTrailing) {
                        if usesSearchableContents {
                            Button {
                                showsContents = true
                            } label: {
                                contentsIcon
                            }
                            .accessibilityIdentifier("dynastyContents")
                        } else {
                            Menu {
                                ForEach(profile.sections) { section in
                                    Button(section.title) {
                                        proxy.scrollTo(DynastyContentsDestination.chapter(section.id), anchor: .top)
                                    }
                                    .accessibilityIdentifier("dynastyChapter_\(section.id)")
                                }
                            } label: {
                                contentsIcon
                            }
                            .menuOrder(.fixed)
                            .accessibilityIdentifier("dynastyContents")
                        }
                    }
                }
            }
            .sheet(isPresented: $showsContents, onDismiss: {
                guard let destination = contentsDestination else { return }
                contentsDestination = nil
                proxy.scrollTo(destination, anchor: .top)
            }) {
                DynastyContentsSheet(
                    sections: profile.sections,
                    readingTitles: Dictionary(uniqueKeysWithValues: store.content.objects.map { ($0.id, $0.title) }),
                    hasSources: !profile.sources.isEmpty
                ) { destination in
                    contentsDestination = destination
                    showsContents = false
                }
            }
        }
        .background(Theme.paper)
        .navigationTitle(dynasty.interpretationTitle)
        .navigationBarTitleDisplayMode(.inline)
        .toolbarBackground(Theme.paper, for: .navigationBar)
        .toolbarBackground(.visible, for: .navigationBar)
        .accessibilityIdentifier("dynastyInterpretationPage_\(dynasty.id)")
    }

    private var contentsIcon: some View {
        Image(systemName: "list.bullet")
            .font(.system(size: 17, weight: .medium))
            .accessibilityLabel("目录")
    }
}

private struct DynastyContentsSheet: View {
    let sections: [DynastySection]
    let readingTitles: [String: String]
    let hasSources: Bool
    let onSelect: (DynastyContentsDestination) -> Void

    @Environment(\.dismiss) private var dismiss
    @FocusState private var searchIsFocused: Bool
    @State private var query = ""

    private var keyword: String { query.trimmingCharacters(in: .whitespacesAndNewlines) }

    private var matches: [DynastySection] {
        guard !keyword.isEmpty else { return sections }
        return sections.filter { section in
            section.title.localizedStandardContains(keyword)
                || matchingReading(in: section) != nil
                || (keyword.allSatisfy(\.isNumber) && section.text.localizedStandardContains(keyword))
        }
    }

    private func matchingReading(in section: DynastySection) -> String? {
        guard !keyword.isEmpty, !section.title.localizedStandardContains(keyword) else { return nil }
        return (section.readings ?? [])
            .compactMap { readingTitles[$0] }
            .first { $0.localizedStandardContains(keyword) }
    }

    var body: some View {
        let results = matches
        return NavigationStack {
            VStack(spacing: 0) {
                HStack(spacing: 10) {
                    Image(systemName: "magnifyingglass")
                        .foregroundStyle(Theme.muted)
                        .accessibilityHidden(true)
                    TextField("搜索章节、延伸阅读或年份", text: $query)
                        .foregroundStyle(Theme.text)
                        .focused($searchIsFocused)
                        .autocorrectionDisabled()
                        .submitLabel(.search)
                        .onSubmit { searchIsFocused = false }
                        .accessibilityIdentifier("dynastyContentsSearch")
                    if !query.isEmpty {
                        Button {
                            query = ""
                        } label: {
                            Image(systemName: "xmark.circle.fill")
                                .foregroundStyle(Theme.muted)
                                .frame(minWidth: 44, minHeight: 44)
                        }
                        .accessibilityLabel("清除搜索")
                    }
                }
                .padding(.horizontal, 14)
                .frame(minHeight: 46)
                .background(Theme.line.opacity(0.24), in: RoundedRectangle(cornerRadius: 10))
                .padding(.horizontal, 24)
                .padding(.vertical, 12)

                if results.isEmpty {
                    Text("没有匹配的章节")
                        .foregroundStyle(Theme.muted)
                        .frame(maxWidth: .infinity, maxHeight: .infinity)
                } else {
                    ScrollView {
                        VStack(alignment: .leading, spacing: 0) {
                            ForEach(results) { section in
                                Button {
                                    onSelect(.chapter(section.id))
                                } label: {
                                    VStack(alignment: .leading, spacing: 5) {
                                        Text(section.title)
                                            .font(.body.weight(.medium))
                                            .foregroundStyle(Theme.ink)
                                        if let title = matchingReading(in: section) {
                                            Text(title)
                                                .font(.subheadline)
                                                .foregroundStyle(Theme.muted)
                                        }
                                    }
                                    .multilineTextAlignment(.leading)
                                    .frame(maxWidth: .infinity, minHeight: 44, alignment: .leading)
                                    .padding(.vertical, 7)
                                    .contentShape(Rectangle())
                                }
                                .buttonStyle(QuietRowStyle())
                                .accessibilityIdentifier("dynastyChapter_\(section.id)")
                            }
                        }
                        .padding(.horizontal, 24)
                        .padding(.bottom, 20)
                    }
                    .scrollDismissesKeyboard(.interactively)
                }
            }
            .background(Theme.paper)
            .navigationTitle("目录")
            .navigationBarTitleDisplayMode(.inline)
            .toolbarBackground(Theme.paper, for: .navigationBar)
            .toolbar {
                if hasSources {
                    ToolbarItem(placement: .topBarLeading) {
                        Button("资料与出处") { onSelect(.sources) }
                            .foregroundStyle(Theme.cinnabar)
                            .accessibilityIdentifier("dynastyContentsSources")
                    }
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button("完成") { dismiss() }
                        .foregroundStyle(Theme.cinnabar)
                }
            }
        }
    }
}

private struct ZhouGuideEntry: View {
    let guide: EraGuide
    var body: some View {
        NavigationLink(value: DetailRoute.zhouGuide) {
            VStack(alignment: .leading, spacing: 10) {
                Text("周代专题").font(.caption.weight(.medium)).foregroundStyle(Theme.cinnabar)
                Text(guide.title).font(.system(.title2, design: .serif).weight(.medium)).foregroundStyle(Theme.ink)
                Text(guide.subtitle).font(.subheadline).foregroundStyle(Theme.text).lineSpacing(4)
                Text("\(guide.topics.count)个专题　西周至战国")
                    .font(.caption.monospacedDigit()).foregroundStyle(Theme.muted)
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding(.vertical, 18)
            .overlay(alignment: .top) { Rectangle().fill(Theme.line.opacity(0.55)).frame(height: 0.5) }
            .overlay(alignment: .bottom) { Rectangle().fill(Theme.line.opacity(0.55)).frame(height: 0.5) }
            .contentShape(Rectangle())
        }
        .buttonStyle(QuietRowStyle())
        .accessibilityIdentifier("zhouGuideEntry")
    }
}

struct ZhouGuidePage: View {
    let store: HistoryStore
    @State private var selectedPeriod = "西周"
    private let periods = ["西周", "春秋", "战国"]
    private let categories = ["建国与礼制", "诸侯与争霸", "变法与治理", "思想"]
    private var guide: EraGuide? { store.zhouGuide }
    private var topics: [EraTopic] { guide?.topics.filter { $0.period == selectedPeriod } ?? [] }

    var body: some View {
        ScrollView {
            if let guide {
                VStack(alignment: .leading, spacing: 26) {
                    VStack(alignment: .leading, spacing: 9) {
                        Text(guide.title).font(.system(size: 34, weight: .medium, design: .serif)).foregroundStyle(Theme.ink)
                        Text(guide.overview).font(.body).foregroundStyle(Theme.text).lineSpacing(7)
                    }
                    periodSelector
                    VStack(alignment: .leading, spacing: 26) {
                        ForEach(categories, id: \.self) { category in
                            let items = topics.filter { $0.category == category }
                            if !items.isEmpty { topicGroup(category, items: items) }
                        }
                    }
                }
                .padding(.horizontal, 24).padding(.top, 22).padding(.bottom, Theme.pageBottom)
            }
        }
        .background(Theme.paper).foregroundStyle(Theme.text)
        .navigationTitle("周代人物与思想").navigationBarTitleDisplayMode(.inline)
        .toolbarBackground(Theme.paper, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
        .accessibilityIdentifier("zhouGuidePage")
    }

    private var periodSelector: some View {
        GeometryReader { proxy in
            HStack(spacing: 0) {
                ForEach(Array(periods.enumerated()), id: \.offset) { _, period in
                    let active = selectedPeriod == period
                    Button {
                        withAnimation(.easeOut(duration: 0.18)) { selectedPeriod = period }
                    } label: {
                        VStack(spacing: 9) {
                            Text(period).font(.subheadline).fontWeight(active ? .semibold : .regular)
                                .foregroundStyle(active ? Theme.ink : Theme.muted)
                            Rectangle().fill(active ? Theme.cinnabar : .clear).frame(width: 30, height: 1.5)
                        }
                        .frame(width: proxy.size.width / 3)
                        .frame(minHeight: 44)
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(QuietRowStyle())
                    .accessibilityIdentifier("zhouPeriod_\(period)")
                    .accessibilityAddTraits(active ? .isSelected : [])
                }
            }
        }.frame(height: 44)
    }

    private func topicGroup(_ category: String, items: [EraTopic]) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            Text(category).font(.caption.weight(.medium)).foregroundStyle(Theme.cinnabar).padding(.bottom, 5)
            ForEach(items) { topic in
                NavigationLink(value: DetailRoute.eraTopic(topic.id)) {
                    VStack(alignment: .leading, spacing: 6) {
                        HStack(alignment: .firstTextBaseline, spacing: 12) {
                            Text(topic.name).font(.system(.title3, design: .serif).weight(.medium)).foregroundStyle(Theme.ink)
                            Spacer(minLength: 8)
                            Text(topic.years).font(.caption.monospacedDigit()).foregroundStyle(Theme.muted).multilineTextAlignment(.trailing)
                        }
                        Text(topic.call).font(.subheadline).foregroundStyle(Theme.text)
                    }
                    .frame(maxWidth: .infinity, minHeight: 62, alignment: .leading)
                    .padding(.vertical, 12).contentShape(Rectangle())
                }
                .buttonStyle(QuietRowStyle()).accessibilityIdentifier("zhouTopic_\(topic.id)")
                if topic.id != items.last?.id { Rectangle().fill(Theme.line.opacity(0.45)).frame(height: 0.5) }
            }
        }
    }
}

struct EraTopicPage: View {
    let store: HistoryStore
    let topicID: String

    var body: some View {
        if let topic = store.eraTopic(topicID) {
            ScrollView {
                VStack(alignment: .leading, spacing: 26) {
                    VStack(alignment: .leading, spacing: 8) {
                        Text([topic.period, topic.category].compactMap { $0 }.joined(separator: "　"))
                            .font(.caption.weight(.medium)).foregroundStyle(Theme.cinnabar)
                        Text(topic.name).font(.system(size: 38, weight: .medium, design: .serif)).foregroundStyle(Theme.ink)
                        Text(topic.call).font(.title3).foregroundStyle(Theme.text)
                        Text(topic.years).font(.caption.monospacedDigit()).foregroundStyle(Theme.muted)
                    }
                    Text(topic.summary).font(.body).foregroundStyle(Theme.text).lineSpacing(7)
                    VStack(alignment: .leading, spacing: 0) {
                        ForEach(topic.sections) { section in
                            VStack(alignment: .leading, spacing: 10) {
                                Text(section.title).font(.system(.title3, design: .serif).weight(.medium)).foregroundStyle(Theme.ink)
                                Text(section.text).font(.body).foregroundStyle(Theme.text).lineSpacing(7).fixedSize(horizontal: false, vertical: true)
                            }.padding(.vertical, 17)
                            if section.id != topic.sections.last?.id { Divider().overlay(Theme.line.opacity(0.5)) }
                        }
                    }
                    VStack(alignment: .leading, spacing: 10) {
                        Text("资料依据").font(.system(.headline, design: .serif)).foregroundStyle(Theme.ink)
                        Text("来源标签说明发布或承载机构；古籍开放转录用于核对原文，不等同官方校勘版本。")
                            .font(.caption).foregroundStyle(Theme.muted).lineSpacing(4)
                            .accessibilityIdentifier("zhouSourceProvenanceNote")
                        ForEach(Array(topic.sources.enumerated()), id: \.element.id) { index, source in
                            if let url = URL(string: source.url) {
                                HStack(alignment: .top, spacing: 12) {
                                    Text(String(format: "%02d", index + 1))
                                        .font(.caption2.monospacedDigit().weight(.medium)).foregroundStyle(Theme.cinnabar)
                                        .frame(width: 24, alignment: .leading).padding(.top, 3).accessibilityHidden(true)
                                    Link(destination: url) {
                                        VStack(alignment: .leading, spacing: 5) {
                                            Text("\(source.provenance.rawValue)　\(source.host)")
                                                .font(.caption2.weight(.medium)).foregroundStyle(Theme.cinnabar)
                                                .accessibilityIdentifier("zhouSourceKind_\(index)")
                                            Text(source.title)
                                                .font(.caption).foregroundStyle(Theme.text)
                                                .multilineTextAlignment(.leading)
                                        }
                                        .frame(maxWidth: .infinity, minHeight: 44, alignment: .leading)
                                    }
                                    .buttonStyle(QuietRowStyle())
                                }
                            }
                        }
                    }
                }.padding(.horizontal, 24).padding(.top, 22).padding(.bottom, Theme.pageBottom)
            }
            .background(Theme.paper).foregroundStyle(Theme.text)
            .navigationTitle(topic.name).navigationBarTitleDisplayMode(.inline)
            .toolbarBackground(Theme.paper, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
            .accessibilityIdentifier("eraTopic_\(topic.id)")
        } else {
            ContentUnavailableView("人物资料未能载入", systemImage: "book.closed")
        }
    }
}

struct DynastyOverviewBlock: View {
    let title, text: String
    private var paragraphs: [String] { text.components(separatedBy: "\n\n").filter { !$0.isEmpty } }
    var body: some View {
        VStack(alignment: .leading, spacing: 13) {
            Text(title).font(.system(.title3, design: .serif).weight(.medium)).foregroundStyle(Theme.ink)
            ForEach(Array(paragraphs.enumerated()), id: \.offset) { _, paragraph in
                Text(paragraph).font(.body).foregroundStyle(Theme.text).lineSpacing(7).fixedSize(horizontal: false, vertical: true)
            }
        }
    }
}

struct TerritoryMapCard: View {
    let store: HistoryStore
    let map: TerritoryMap

    private func color(_ tone: String) -> Color {
        switch tone {
        case "red": return Theme.cinnabar
        case "ochre": return Color(red: 157/255, green: 117/255, blue: 62/255)
        case "slate": return Color(red: 91/255, green: 105/255, blue: 112/255)
        default: return Theme.ink
        }
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 12) {
            HStack(alignment: .firstTextBaseline) {
                Text("疆域与格局").font(.system(.title3, design: .serif).weight(.medium)).foregroundStyle(Theme.ink)
                Spacer()
                Text(map.date).font(.caption.monospacedDigit()).foregroundStyle(Theme.cinnabar)
            }
            Map(initialPosition: .region(MKCoordinateRegion(
                center: CLLocationCoordinate2D(latitude: map.centerLatitude, longitude: map.centerLongitude),
                span: MKCoordinateSpan(latitudeDelta: map.latitudeDelta, longitudeDelta: map.longitudeDelta)
            )), interactionModes: []) {
                ForEach(map.regions) { region in
                    MapPolygon(coordinates: region.points.map { CLLocationCoordinate2D(latitude: $0.latitude, longitude: $0.longitude) })
                        .foregroundStyle(color(region.tone).opacity(0.30))
                        .stroke(color(region.tone), lineWidth: 1.4)
                    Annotation("", coordinate: CLLocationCoordinate2D(latitude: region.labelLatitude, longitude: region.labelLongitude)) {
                        Text(region.name).font(.caption2.weight(.semibold)).foregroundStyle(color(region.tone))
                            .padding(.horizontal, 5).padding(.vertical, 2)
                            .background(Theme.paper.opacity(0.92), in: RoundedRectangle(cornerRadius: 2))
                    }
                }
            }
            .mapStyle(.standard(elevation: .flat, pointsOfInterest: .excludingAll, showsTraffic: false))
            .frame(height: 260)
            .clipShape(RoundedRectangle(cornerRadius: 8))
            .accessibilityIdentifier("territoryMap_\(map.id)")
            Text(map.caption).font(.caption).foregroundStyle(Theme.muted).lineSpacing(4)
            if map.regions.count > 1 {
                LazyVGrid(columns: [GridItem(.adaptive(minimum: 92), alignment: .leading)], alignment: .leading, spacing: 8) {
                    ForEach(map.regions) { region in
                        HStack(spacing: 7) {
                            Rectangle().fill(color(region.tone)).frame(width: 18, height: 1.5)
                            Text(region.name)
                        }
                        .accessibilityElement(children: .combine)
                        .accessibilityIdentifier("mapLegend_\(map.id)_\(region.id)")
                    }
                }.font(.caption2).foregroundStyle(Theme.muted)
            }
            DisclosureGroup("地图依据") {
                SourcesView(store: store, ids: map.sources, compact: true).padding(.top, 8)
            }.font(.caption).foregroundStyle(Theme.muted)
        }
    }
}

struct PrehistorySitePage: View {
    let store: HistoryStore
    let siteID: String

    var body: some View {
        if let site = store.prehistorySite(siteID) {
            ScrollView {
                VStack(alignment: .leading, spacing: 28) {
                    VStack(alignment: .leading, spacing: 8) {
                        Text(site.period).font(.caption.monospacedDigit()).foregroundStyle(Theme.cinnabar)
                        Text(site.name).font(.system(.largeTitle, design: .serif).weight(.medium)).foregroundStyle(Theme.ink)
                        Text(site.location).font(.subheadline).foregroundStyle(Theme.muted)
                    }
                    Text(site.summary).font(.title3).foregroundStyle(Theme.text).lineSpacing(5)
                    if let sections = site.sections, !sections.isEmpty {
                        ForEach(sections) { section in
                            SiteTextBlock(title: section.title, text: section.text)
                                .accessibilityIdentifier("prehistorySection_\(section.id)")
                        }
                    } else {
                        SiteTextBlock(title: "发现了什么", text: site.discovery)
                        SiteTextBlock(title: "为什么重要", text: site.significance)
                    }
                    if let note = site.evidenceNote, !note.isEmpty {
                        SiteTextBlock(title: "证据如何解读", text: note)
                    }
                    SourcesView(store: store, ids: site.sources)
                }.padding(.horizontal, 24).padding(.top, 22).padding(.bottom, Theme.pageBottom)
            }
            .background(Theme.paper)
            .navigationTitle(site.name)
            .navigationBarTitleDisplayMode(.inline).toolbarBackground(Theme.paper, for: .navigationBar).toolbarBackground(.visible, for: .navigationBar)
            .accessibilityIdentifier("prehistorySiteDetail_\(siteID)")
        } else {
            ContentUnavailableView("未找到遗址", systemImage: "mappin.slash")
        }
    }
}

private struct SiteTextBlock: View {
    let title, text: String
    var body: some View {
        VStack(alignment: .leading, spacing: 9) {
            Text(title).font(.system(.headline, design: .serif)).foregroundStyle(Theme.ink)
            Text(text).font(.body).foregroundStyle(Theme.text).lineSpacing(7)
        }
    }
}
