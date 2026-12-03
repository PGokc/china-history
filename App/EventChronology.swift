import Foundation

/// Display dates retain their original precision. A broad period may have an
/// editorial placement year, which is an ordering aid rather than an event date.
enum EventChronology {
    private static let recordedMonth: NSRegularExpression = {
        let month = #"(?:正|冬|腊|臘|十[一二]?|[一二三四五六七八九]|[0-9]{1,2})"#
        let year = #"^(?:([0-9]{3,4})年|[^0-9年月载載—–－-]+[年载載])"#
        return try! NSRegularExpression(
            pattern: year + #"[春夏秋冬]?\s*([闰閏]?)(\#(month))(?:月(?:([0-9]{1,2})(?:[—–至－-][0-9]{1,2})?日)?|[—–至－-][闰閏]?\#(month)月)"#
        )
    }()
    private static let monthNumbers = [
        "正": 1, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6,
        "七": 7, "八": 8, "九": 9, "十": 10, "十一": 11, "十二": 12,
        "冬": 11, "腊": 12, "臘": 12
    ]

    static func year(_ label: String, placement: Int? = nil) -> Int? {
        if let placement { return placement }
        let digits = label.prefix(while: { $0.isNumber })
        guard (3...4).contains(digits.count), !label.dropFirst(digits.count).hasPrefix("世纪") else { return nil }
        return Int(digits)
    }

    static func precedes(_ lhs: HistoryEvent, _ rhs: HistoryEvent) -> Bool {
        let a = year(lhs.year, placement: lhs.sortYear) ?? Int.max
        let b = year(rhs.year, placement: rhs.sortYear) ?? Int.max
        guard a == b else { return a < b }
        if a != Int.max {
            let leftDate = dateOrder(lhs, in: a) ?? Int.max
            let rightDate = dateOrder(rhs, in: b) ?? Int.max
            if leftDate != rightDate { return leftDate < rightDate }
        }
        return lhs.id < rhs.id
    }

    /// Use the start month of a range and keep undated events after recorded dates
    /// unless a source puts them before a known day in the same month.
    private static func dateOrder(_ event: HistoryEvent, in year: Int) -> Int? {
        let label = event.year
        let input = label as NSString
        guard let match = recordedMonth.firstMatch(in: label, range: NSRange(location: 0, length: input.length)) else {
            return nil
        }
        let yearRange = match.range(at: 1)
        let cycle: Int
        if yearRange.location != NSNotFound {
            guard Int(input.substring(with: yearRange)) == year else { return nil }
            cycle = 0
        } else {
            guard label.contains("（\(year)）") || label.contains("（\(year)年系年）") else { return nil }
            // A late lunar month sometimes falls in January of the next civil year.
            cycle = (event.lunarYear ?? year) - year
        }
        let month = input.substring(with: match.range(at: 3))
        guard let number = Int(month) ?? monthNumbers[month], (1...12).contains(number) else { return nil }
        let monthOrder = (cycle * 12 + number) * 2 + (match.range(at: 2).length > 0 ? 1 : 0)
        let dayRange = match.range(at: 4)
        let day = dayRange.location == NSNotFound ? nil : Int(input.substring(with: dayRange))
        let exactOrder = day.flatMap { (1...31).contains($0) ? $0 * 2 : nil }
        let precedingOrder = event.lunarDayBefore.flatMap { (1...31).contains($0) ? $0 * 2 - 1 : nil }
        return monthOrder * 64 + (exactOrder ?? precedingOrder ?? 63)
    }
}
