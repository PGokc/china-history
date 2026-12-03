import Foundation

struct HistoryEvent: Codable, Identifiable {
    let id, year, title, body, impact, kind: String
    /// Editorial placement for period labels; never displayed as an exact date.
    let sortYear: Int?
    /// Era-calendar year when it differs from the placement year.
    let lunarYear: Int?
    /// A known later day in the same lunar month, used when the exact day is unrecorded.
    let lunarDayBefore: Int?
    let category: String?
    let people, sources: [String]
    let peopleRoles: [String: String]?
    let objects: [String]?
}
