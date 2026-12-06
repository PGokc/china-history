import SwiftUI

struct FamilyConstellationPage: View {
    private enum Mode: String, CaseIterable {
        case kinship = "亲属关系"
        case succession = "皇位承继"
    }

    private struct Relative: Identifiable {
        let id: String
        let role: String
    }

    private struct RelativeGroup: Identifiable {
        let title: String
        let people: [Relative]
        var id: String { title }
    }

    private struct Star {
        let relative: Relative
        let x: CGFloat
        let y: CGFloat

        func point(in size: CGSize) -> CGPoint {
            CGPoint(x: size.width * x, y: size.height * y)
        }
    }

    static let yongzheng = "q_yongzheng"
    private static let reignIDs = ["q_kangxi", yongzheng, "q_qianlong"]
    private static let featuredChildren = ["q_hongshi", "q_qianlong", "q_hongzhou"]

    let store: HistoryStore
    @State private var mode = Mode.kinship
    @State private var kinFocus = Self.yongzheng
    @State private var reignFocus = Self.yongzheng
    @State private var showsMore = false
    @Environment(\.dynamicTypeSize) private var typeSize
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    private var focusID: String { mode == .kinship ? kinFocus : reignFocus }
    private var reigns: [Succession] { store.sequence(in: "qing").filter { Self.reignIDs.contains($0.person) } }

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 16) {
                VStack(alignment: .leading, spacing: 7) {
                    Text("雍正家族")
                        .font(.system(.largeTitle, design: .serif).weight(.medium))
                        .foregroundStyle(Theme.ink)
                    Text(mode == .kinship ? "点选人物，沿亲属关系继续看。" : "点选帝王，查看这一段的即位次序。")
                        .font(.subheadline)
                        .foregroundStyle(Theme.muted)
                }
                modeSelector
                if mode == .kinship {
                    let groups = relativeGroups
                    if typeSize.isAccessibilitySize {
                        Text(name(focusID))
                            .font(.title.weight(.medium))
                            .foregroundStyle(Theme.ink)
                            .accessibilityIdentifier("constellationFocus")
                        ForEach(groups) { relativeList($0) }
                    } else {
                        let stars = chartStars(from: groups)
                        let plottedIDs = Set(stars.map(\.relative.id))
                        kinshipChart(stars)
                            .id(focusID)
                            .transition(.opacity)
                        let remainder = groups.map { group in
                            RelativeGroup(title: group.title, people: group.people.filter { !plottedIDs.contains($0.id) })
                        }.filter { !$0.people.isEmpty }
                        if !remainder.isEmpty {
                            DisclosureGroup("其他亲属", isExpanded: $showsMore) {
                                VStack(alignment: .leading, spacing: 12) {
                                    ForEach(remainder) { relativeList($0) }
                                }.padding(.top, 12)
                            }
                            .font(.subheadline)
                            .tint(Theme.ink)
                            .accessibilityIdentifier("constellationMore")
                        }
                    }
                } else {
                    successionChart
                }
                actions
            }
            .padding(.horizontal, 24)
            .padding(.top, 16)
            .padding(.bottom, 24)
        }
        .background(Theme.paper)
        .navigationTitle("家族星图")
        .navigationBarTitleDisplayMode(.inline)
        .toolbarBackground(Theme.paper, for: .navigationBar)
        .toolbarBackground(.visible, for: .navigationBar)
        .toolbar(.hidden, for: .tabBar)
    }

    private var modeSelector: some View {
        HStack(spacing: 0) {
            ForEach(Mode.allCases, id: \.self) { item in
                Button {
                    mode = item
                } label: {
                    Text(item.rawValue)
                        .font(.subheadline.weight(mode == item ? .semibold : .regular))
                        .foregroundStyle(mode == item ? Theme.cinnabar : Theme.ink)
                        .multilineTextAlignment(.center)
                        .padding(.vertical, 8)
                        .frame(maxWidth: .infinity, minHeight: 44)
                        .contentShape(Rectangle())
                        .overlay(alignment: .bottom) {
                            Rectangle()
                                .fill(mode == item ? Theme.cinnabar : Theme.line.opacity(0.5))
                                .frame(height: mode == item ? 2 : 0.5)
                        }
                }
                .buttonStyle(.plain)
                .accessibilityAddTraits(mode == item ? .isSelected : [])
                .accessibilityIdentifier(item == .kinship ? "constellationKinship" : "constellationSuccession")
            }
        }
    }

    private var relativeGroups: [RelativeGroup] {
        [
            RelativeGroup(title: "父母与嗣亲", people: store.parents(focusID).map {
                Relative(id: $0.to, role: store.parentLabel($0.kind))
            }),
            RelativeGroup(title: "配偶与后妃", people: store.spouses(focusID).map {
                Relative(id: $0.id, role: $0.call)
            }),
            RelativeGroup(title: "同辈", people: store.siblings(store.person(focusID)).map {
                Relative(id: $0.id, role: store.siblingLabel($0, relativeTo: store.person(focusID)))
            }),
            RelativeGroup(title: store.childrenHeading(focusID), people: store.children(focusID).map {
                Relative(id: $0.id, role: store.childLabel($0, of: focusID))
            })
        ].filter { !$0.people.isEmpty }
    }

    private func chartStars(from groups: [RelativeGroup]) -> [Star] {
        func assigned(_ people: [Relative], to points: [(CGFloat, CGFloat)]) -> [Star] {
            zip(people, points).map { Star(relative: $0.0, x: $0.1.0, y: $0.1.1) }
        }
        func people(in title: String) -> [Relative] { groups.first(where: { $0.title == title })?.people ?? [] }

        let parents = people(in: "父母与嗣亲")
        let spouses = people(in: "配偶与后妃")
        let siblings = people(in: "同辈")
        let children = people(in: store.childrenHeading(focusID))
        let chartChildren = focusID == Self.yongzheng
            ? Self.featuredChildren.compactMap { id in children.first(where: { $0.id == id }) }
            : Array(children.prefix(3))
        let childPoints: [(CGFloat, CGFloat)] = switch chartChildren.count {
        case 1: [(0.5, 0.79)]
        case 2: [(0.29, 0.77), (0.71, 0.77)]
        default: [(0.18, 0.75), (0.5, 0.8), (0.82, 0.75)]
        }

        let preferredSibling = siblings.first { $0.id == (focusID == Self.yongzheng ? "q_yinxiang" : "q_hongzhou") }
            ?? siblings.first { Self.featuredChildren.contains($0.id) }
            ?? siblings.first
        let otherSibling = siblings.first { $0.id != preferredSibling?.id && Self.featuredChildren.contains($0.id) }
            ?? siblings.first { $0.id != preferredSibling?.id }
        let right = preferredSibling.map { [$0] } ?? Array(spouses.dropFirst().prefix(1))
        let left = spouses.first.map { [$0] } ?? otherSibling.map { [$0] } ?? []
        let parentPoints: [(CGFloat, CGFloat)] = parents.count == 1 ? [(0.5, 0.12)] : [(0.27, 0.13), (0.73, 0.13)]
        return assigned(parents, to: parentPoints)
            + assigned(left, to: [(0.14, 0.43)])
            + assigned(right, to: [(0.86, 0.43)])
            + assigned(chartChildren, to: childPoints)
    }

    private func kinshipChart(_ stars: [Star]) -> some View {
        GeometryReader { geometry in
            let size = geometry.size
            let center = CGPoint(x: size.width * 0.5, y: size.height * 0.43)
            ZStack {
                Canvas { context, _ in
                    for radius in [size.width * 0.27, size.width * 0.42] {
                        let orbit = CGRect(x: center.x - radius, y: center.y - radius, width: radius * 2, height: radius * 2)
                        context.stroke(Path(ellipseIn: orbit), with: .color(Theme.line.opacity(0.48)), lineWidth: 0.75)
                    }
                    for star in stars {
                        let target = star.point(in: size)
                        let secondary = ["嗣父", "嗣母", "嗣子", "礼制承继"].contains(star.relative.role)
                        context.stroke(Path { path in
                            path.move(to: center)
                            path.addLine(to: target)
                        }, with: .color(Theme.ink.opacity(0.33)),
                           style: StrokeStyle(lineWidth: 0.85, dash: secondary ? [3, 3] : []))
                    }
                }.accessibilityHidden(true)
                ForEach(stars, id: \.relative.id) { star in
                    let point = star.point(in: size)
                    starButton(star.relative, width: size.width * 0.28)
                        .position(x: point.x, y: point.y + 24)
                }
                focusStar
                    .position(x: center.x, y: center.y + 19)
            }
        }
        .frame(height: 372)
        .background {
            RadialGradient(colors: [Theme.ink.opacity(0.035), Theme.paper], center: .center, startRadius: 8, endRadius: 185)
        }
        .dynamicTypeSize(...DynamicTypeSize.large)
    }

    private var focusStar: some View {
        VStack(spacing: 5) {
            Text(name(focusID))
                .font(.system(.title3, design: .serif).weight(.semibold))
                .foregroundStyle(Theme.paper)
                .lineLimit(2)
                .multilineTextAlignment(.center)
                .frame(width: 82, height: 82)
                .background(Theme.ink, in: Circle())
                .overlay { Circle().inset(by: 4).strokeBorder(Theme.paper.opacity(0.38), lineWidth: 0.75) }
            Text(store.person(focusID).call)
                .font(.caption.weight(.medium))
                .foregroundStyle(Theme.ink)
                .lineLimit(1)
                .padding(.horizontal, 4)
                .background(Theme.paper)
        }
        .frame(width: 142, height: 120, alignment: .top)
        .accessibilityElement(children: .combine)
        .accessibilityLabel("中心人物，\(name(focusID))，\(store.person(focusID).call)")
        .accessibilityIdentifier("constellationFocus")
    }

    private func starButton(_ relative: Relative, width: CGFloat) -> some View {
        Button { select(relative.id) } label: {
            VStack(spacing: 3) {
                Circle()
                    .strokeBorder(Theme.ink.opacity(0.48), lineWidth: 1)
                    .background(Theme.paper, in: Circle())
                    .overlay { Circle().fill(Theme.ink).frame(width: 6, height: 6) }
                    .frame(width: 18, height: 18)
                VStack(spacing: 3) {
                    Text(name(relative.id))
                        .font(.system(.subheadline, design: .serif).weight(.semibold))
                        .foregroundStyle(Theme.ink)
                        .lineLimit(1)
                    Text(relative.role)
                        .font(.caption2)
                        .foregroundStyle(Theme.muted)
                        .lineLimit(1)
                }
                .padding(.horizontal, 2)
                .background(Theme.paper)
            }
            .frame(width: width, height: 66, alignment: .top)
            .contentShape(Rectangle())
        }
        .buttonStyle(QuietRowStyle())
        .accessibilityLabel("\(name(relative.id))，\(relative.role)")
        .accessibilityHint("设为中心人物")
        .accessibilityIdentifier("constellationPerson_\(relative.id)")
    }

    private func relativeList(_ group: RelativeGroup) -> some View {
        VStack(alignment: .leading, spacing: 2) {
            Text(group.title)
                .font(.caption.weight(.medium))
                .foregroundStyle(Theme.muted)
            ForEach(group.people) { relative in
                Button { select(relative.id) } label: {
                    HStack(alignment: .firstTextBaseline, spacing: 12) {
                        Text(name(relative.id)).font(.headline).foregroundStyle(Theme.ink)
                        Spacer(minLength: 0)
                        Text(relative.role).font(.subheadline).foregroundStyle(Theme.muted)
                    }
                    .frame(minHeight: 44)
                    .contentShape(Rectangle())
                }
                .buttonStyle(QuietRowStyle())
                .accessibilityHint("设为中心人物")
                .accessibilityIdentifier("constellationPerson_\(relative.id)")
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }

    private var successionChart: some View {
        VStack(alignment: .leading, spacing: 0) {
            ForEach(reigns) { reign in
                let active = reign.person == focusID
                Button { select(reign.person) } label: {
                    HStack(spacing: 14) {
                        Circle()
                            .fill(active ? Theme.cinnabar : Theme.paper)
                            .overlay { Circle().strokeBorder(Theme.cinnabar, lineWidth: 1) }
                            .frame(width: 14, height: 14)
                            .accessibilityHidden(true)
                        VStack(alignment: .leading, spacing: 4) {
                            Text(store.person(reign.person).call)
                                .font(.system(.headline, design: .serif))
                                .foregroundStyle(active ? Theme.cinnabar : Theme.ink)
                            Text("\(name(reign.person))　\(reign.years)")
                                .font(.subheadline.monospacedDigit())
                                .foregroundStyle(Theme.muted)
                        }
                        Spacer(minLength: 0)
                    }
                    .padding(.vertical, 14)
                    .padding(.horizontal, 14)
                    .frame(minHeight: 82)
                    .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityAddTraits(active ? .isSelected : [])
                .accessibilityHint("设为中心人物")
                .accessibilityIdentifier("constellationReign_\(reign.person)")
            }
        }
        .background(alignment: .leading) {
            Rectangle()
                .fill(Theme.cinnabar.opacity(0.48))
                .frame(width: 1)
                .padding(.vertical, 38)
                .padding(.leading, 20.5)
                .accessibilityHidden(true)
        }
        .padding(.vertical, 20)
    }

    private var actions: some View {
        ViewThatFits(in: .horizontal) {
            HStack(spacing: 16) { focusActions }
            VStack(alignment: .leading, spacing: 4) { focusActions }
        }
        .font(.subheadline)
        .foregroundStyle(Theme.cinnabar)
    }

    @ViewBuilder private var focusActions: some View {
        NavigationLink("查看\(name(focusID))详情", value: DetailRoute.person(focusID))
            .frame(minHeight: 44)
            .accessibilityIdentifier("constellationPersonDetail")
        if focusID != Self.yongzheng {
            Button("回到雍正") { select(Self.yongzheng) }
                .frame(minHeight: 44)
                .accessibilityIdentifier("constellationReset")
        }
    }

    private func name(_ id: String) -> String {
        store.person(id).name.replacingOccurrences(of: "爱新觉罗·", with: "")
    }

    private func select(_ id: String) {
        withAnimation(reduceMotion ? nil : .easeInOut(duration: 0.2)) {
            switch mode {
            case .kinship:
                kinFocus = id
                if Self.reignIDs.contains(id) { reignFocus = id }
                showsMore = false
            case .succession:
                reignFocus = id
            }
        }
    }
}
