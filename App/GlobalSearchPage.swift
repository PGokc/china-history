import SwiftUI

struct GlobalSearchLink: View {
    var body: some View {
        NavigationLink(value: DetailRoute.search) {
            Image(systemName: "magnifyingglass")
        }
        .accessibilityLabel("全局检索")
        .accessibilityIdentifier("globalSearch")
    }
}

struct GlobalSearchPage: View {
    let store: HistoryStore
    @State private var query = ""

    private var term: String {
        query.trimmingCharacters(in: .whitespacesAndNewlines)
    }

    private struct Results {
        let people: [Person]
        let events: [HistoryEvent]
        let artifacts: [Artifact]
        let tombs: [Tomb]
        let dynasties: [Dynasty]
        let sites: [PrehistorySite]
        let topics: [EraTopic]

        var total: Int {
            people.count + events.count + artifacts.count + tombs.count + dynasties.count + sites.count + topics.count
        }

        var display: Results {
            Results(people: Array(people.prefix(16)), events: Array(events.prefix(20)),
                    artifacts: Array(artifacts.prefix(16)), tombs: Array(tombs.prefix(12)),
                    dynasties: Array(dynasties.prefix(16)), sites: Array(sites.prefix(12)),
                    topics: Array(topics.prefix(12)))
        }
    }

    private func personCoreText(_ person: Person) -> [String] {
        [person.name, person.call, person.temple, person.era, person.reign, person.summary, person.kind, person.note]
    }

    private func personRank(_ person: Person, for term: String) -> Int {
        if person.name.compare(term, options: [.caseInsensitive, .diacriticInsensitive]) == .orderedSame { return 0 }
        if person.call.compare(term, options: [.caseInsensitive, .diacriticInsensitive]) == .orderedSame { return 1 }
        if person.name.localizedStandardContains(term) || person.call.localizedStandardContains(term) { return 2 }
        return 3
    }

    private func findResults(for term: String) -> Results {
        func contains(_ value: String) -> Bool { value.localizedStandardContains(term) }
        func matches(_ values: [String]) -> Bool { values.contains(where: contains) }

        let directPeople = store.content.people.filter { matches(personCoreText($0)) }
        let broadSearch = directPeople.isEmpty
        let matchingPeople = broadSearch ? store.content.people.filter { person in
            guard let article = store.article(person.id) else { return false }
            return matches([article.title, article.dek])
                || article.sections.contains { contains($0.title) || contains($0.text) }
        } : directPeople
        let people = matchingPeople.sorted { lhs, rhs in
            let a = personRank(lhs, for: term)
            let b = personRank(rhs, for: term)
            return a == b ? lhs.name.localizedStandardCompare(rhs.name) == .orderedAscending : a < b
        }
        let events = store.content.events.filter { event in
            matches([event.title, event.year, event.kind])
                || (broadSearch && (matches([event.body, event.impact])
                    || event.people.contains { contains(store.person($0).name) }))
        }.sorted { lhs, rhs in
            let leftTitleMatches = contains(lhs.title)
            let rightTitleMatches = contains(rhs.title)
            return leftTitleMatches == rightTitleMatches ? EventChronology.precedes(lhs, rhs) : leftTitleMatches
        }
        let artifacts = store.content.objects.filter { artifact in
            matches([artifact.title, artifact.subtitle])
                || (broadSearch && (matches([artifact.body, artifact.note])
                    || artifact.people.contains { contains(store.person($0).name) }))
        }
        let tombs = (store.content.tombs ?? []).filter { tomb in
            let owner = store.person(tomb.person)
            let dynastyName = store.dynasty(store.dynastyID(for: owner.id))?.name ?? ""
            return matches([tomb.title, tomb.area, tomb.location, tomb.status,
                            dynastyName + owner.call + tomb.title, owner.call + tomb.title, owner.name + tomb.title])
                || (broadSearch && (matches([tomb.body, tomb.note]) || contains(owner.name)))
        }
        let dynasties = (store.content.dynasties ?? []).filter { matches([$0.name, $0.years, $0.note]) }
        let sites = (store.content.prehistorySites ?? []).filter { site in
            matches([site.name, site.period, site.location, site.province, site.summary, site.discovery,
                     site.significance, site.evidenceNote ?? ""])
                || (site.aliases ?? []).contains(where: contains)
                || (site.sections ?? []).contains { contains($0.title) || contains($0.text) }
        }
        let topics = (store.zhouGuide?.topics ?? []).filter { topic in
            matches([topic.name, topic.call, topic.years, topic.category, topic.summary])
                || topic.sections.contains { contains($0.title) || contains($0.text) }
        }
        return Results(people: people, events: events, artifacts: artifacts, tombs: tombs,
                       dynasties: dynasties, sites: sites, topics: topics)
    }

    var body: some View {
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 26) {
                if term.isEmpty {
                    introduction
                } else {
                    let results = findResults(for: term)
                    let display = results.display
                    if results.total == 0 {
                        noResults
                    } else {
                        Text(display.total < results.total
                             ? "找到 \(results.total) 项，显示相关度较高的前 \(display.total) 项"
                             : "找到 \(results.total) 项相关内容")
                            .font(.subheadline).foregroundStyle(Theme.muted)
                            .accessibilityIdentifier("searchResultCount")
                        if !display.people.isEmpty { peopleSection(display.people, total: results.people.count) }
                        if !display.events.isEmpty { eventsSection(display.events, total: results.events.count) }
                        if !display.artifacts.isEmpty || !display.tombs.isEmpty {
                            heritageSection(display, total: results.artifacts.count + results.tombs.count)
                        }
                        if !display.dynasties.isEmpty || !display.sites.isEmpty || !display.topics.isEmpty {
                            periodSection(display, total: results.dynasties.count + results.sites.count + results.topics.count)
                        }
                    }
                }
            }
            .padding(.horizontal, 24).padding(.top, 18).padding(.bottom, Theme.pageBottom)
        }
        .scrollDismissesKeyboard(.immediately)
        .background(Theme.paper)
        .foregroundStyle(Theme.text)
        .navigationTitle("全局检索")
        .navigationBarTitleDisplayMode(.inline)
        .toolbarBackground(Theme.paper, for: .navigationBar)
        .toolbarBackground(.visible, for: .navigationBar)
        .searchable(text: $query, placement: .navigationBarDrawer(displayMode: .always), prompt: "人物、事件、遗珍、陵寝")
    }

    private var introduction: some View {
        VStack(alignment: .leading, spacing: 16) {
            Text("从全部历史内容中查找")
                .font(.system(.title2, design: .serif).weight(.semibold)).foregroundStyle(Theme.ink)
            Text("可以输入人物姓名、年号、事件、典籍、器物、遗址或陵寝。结果会保留所属朝代和年代，方便判断同名人物与相近事件。")
                .font(.body).lineSpacing(6).foregroundStyle(Theme.text)
            Text("从这里开始").font(.caption).foregroundStyle(Theme.cinnabar).padding(.top, 4)
            LazyVGrid(columns: [GridItem(.flexible(), alignment: .leading), GridItem(.flexible(), alignment: .leading)], spacing: 12) {
                suggestion("北京人", detail: "史前遗址")
                suggestion("雍正", detail: "人物与时代")
                suggestion("营造法式", detail: "典籍与建筑")
                suggestion("赤壁", detail: "人物与事件")
            }
        }
        .padding(.top, 10)
        .accessibilityIdentifier("searchIntroduction")
    }

    private func suggestion(_ value: String, detail: String) -> some View {
        Button { query = value } label: {
            VStack(alignment: .leading, spacing: 3) {
                Text(value).font(.headline).foregroundStyle(Theme.ink)
                Text(detail).font(.caption).foregroundStyle(Theme.muted)
            }
            .frame(maxWidth: .infinity, minHeight: 48, alignment: .leading)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier("searchSuggestion_\(value)")
    }

    private var noResults: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text("未找到相关内容")
                .font(.system(.title3, design: .serif).weight(.semibold)).foregroundStyle(Theme.ink)
            Text("可以换用人物姓名、常用称号、年号或更短的关键词。")
                .font(.body).foregroundStyle(Theme.muted)
        }.padding(.top, 12)
    }

    private func peopleSection(_ people: [Person], total: Int) -> some View {
        SearchSection(title: "人物", displayed: people.count, total: total, identifier: "searchSectionCount_people") {
            ForEach(people) { person in
                SearchResultLink(
                    route: .person(person.id),
                    eyebrow: store.dynastyName(store.dynastyID(for: person.id)),
                    title: person.name,
                    subtitle: [person.call, person.kind].filter { !$0.isEmpty }.joined(separator: "　"),
                    identifier: "search_person_\(person.id)"
                )
            }
        }
    }

    private func eventsSection(_ events: [HistoryEvent], total: Int) -> some View {
        SearchSection(title: "历史事件", displayed: events.count, total: total, identifier: "searchSectionCount_events") {
            ForEach(events) { event in
                SearchResultLink(
                    route: .event(event.id),
                    eyebrow: [event.year, event.category ?? event.kind].filter { !$0.isEmpty }.joined(separator: "　"),
                    title: event.title,
                    subtitle: event.body,
                    identifier: "search_event_\(event.id)"
                )
            }
        }
    }

    private func heritageSection(_ results: Results, total: Int) -> some View {
        SearchSection(title: "遗珍与陵寝", displayed: results.artifacts.count + results.tombs.count, total: total, identifier: "searchSectionCount_heritage") {
            ForEach(results.artifacts) { object in
                SearchResultLink(route: .object(object.id), eyebrow: "遗珍", title: object.title, subtitle: object.subtitle, identifier: "search_object_\(object.id)")
            }
            ForEach(results.tombs) { tomb in
                SearchResultLink(route: .tomb(tomb.id), eyebrow: "陵寝　\(tomb.location)", title: tomb.title, subtitle: tomb.status, identifier: "search_tomb_\(tomb.id)")
            }
        }
    }

    private func periodSection(_ results: Results, total: Int) -> some View {
        SearchSection(title: "时期与专题", displayed: results.dynasties.count + results.sites.count + results.topics.count, total: total, identifier: "searchSectionCount_periods") {
            ForEach(results.dynasties) { dynasty in
                SearchResultLink(route: .dynasty(dynasty.id), eyebrow: dynasty.years, title: dynasty.name, subtitle: dynasty.note, identifier: "search_dynasty_\(dynasty.id)")
            }
            ForEach(results.sites) { site in
                SearchResultLink(route: .prehistorySite(site.id), eyebrow: "史前遗址　\(site.province)", title: site.name, subtitle: site.period, identifier: "search_site_\(site.id)")
            }
            ForEach(results.topics) { topic in
                SearchResultLink(route: .eraTopic(topic.id), eyebrow: topic.period ?? topic.category, title: topic.name, subtitle: topic.call, identifier: "search_topic_\(topic.id)")
            }
        }
    }
}

private struct SearchSection<Content: View>: View {
    let title: String
    let displayed, total: Int
    let identifier: String
    @ViewBuilder let content: Content

    var body: some View {
        VStack(alignment: .leading, spacing: 14) {
            HStack(alignment: .firstTextBaseline) {
                Text(title).font(.system(.title3, design: .serif).weight(.semibold)).foregroundStyle(Theme.ink)
                Spacer()
                Text(displayed < total ? "\(displayed)/\(total)项" : "\(total)项")
                    .font(.caption.monospacedDigit()).foregroundStyle(Theme.muted)
                    .accessibilityIdentifier(identifier)
            }
            VStack(alignment: .leading, spacing: 18) { content }
                .padding(18)
                .background(.white.opacity(0.46), in: RoundedRectangle(cornerRadius: 6))
        }
    }
}

private struct SearchResultLink: View {
    let route: DetailRoute
    let eyebrow, title, subtitle, identifier: String

    var body: some View {
        NavigationLink(value: route) {
            VStack(alignment: .leading, spacing: 6) {
                Text(eyebrow).font(.caption).foregroundStyle(Theme.cinnabar)
                Text(title).font(.headline).foregroundStyle(Theme.ink).frame(maxWidth: .infinity, alignment: .leading)
                if !subtitle.isEmpty {
                    Text(subtitle).font(.subheadline).foregroundStyle(Theme.muted).lineLimit(2).lineSpacing(3)
                }
            }
            .contentShape(Rectangle())
        }
        .buttonStyle(QuietRowStyle())
        .accessibilityIdentifier(identifier)
    }
}
