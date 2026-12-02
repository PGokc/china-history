import Foundation

/// Display dates retain their original precision. A broad period may have an
/// editorial placement year, which is an ordering aid rather than an event date.
enum EventChronology {
    private static let recordedMonth: NSRegularExpression = {
        let month = #"(?:正|冬|腊|臘|十[一二]?|[一二三四五六七八九]|[0-9]{1,2})"#
        let year = #"^(?:([0-9]{3,4})年|[^0-9年月—–至－-]+年)"#
        return try! NSRegularExpression(
            pattern: year + #"[春夏秋冬]?\s*([闰閏]?)(\#(month))(?:月|[—–至－-][闰閏]?\#(month)月)"#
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

    static func precedes(_ lhs: String, placement left: Int?, id leftID: String,
                         _ rhs: String, placement right: Int?, id rightID: String) -> Bool {
        let a = year(lhs, placement: left) ?? Int.max
        let b = year(rhs, placement: right) ?? Int.max
        guard a == b else { return a < b }
        if a != Int.max {
            let leftMonth = monthOrder(lhs, in: a) ?? Int.max
            let rightMonth = monthOrder(rhs, in: b) ?? Int.max
            if leftMonth != rightMonth { return leftMonth < rightMonth }
        }
        return leftID < rightID
    }

    /// Use the start month of a dated range. Undated entries keep their ID order
    /// after dated entries in the same year, and intercalary months follow regular months.
    private static func monthOrder(_ label: String, in year: Int) -> Int? {
        let input = label as NSString
        guard let match = recordedMonth.firstMatch(in: label, range: NSRange(location: 0, length: input.length)) else {
            return nil
        }
        let yearRange = match.range(at: 1)
        if yearRange.location != NSNotFound {
            guard Int(input.substring(with: yearRange)) == year else { return nil }
        } else {
            guard label.contains("（\(year)）") || label.contains("（\(year)年系年）") else { return nil }
        }
        let month = input.substring(with: match.range(at: 3))
        guard let number = Int(month) ?? monthNumbers[month], (1...12).contains(number) else { return nil }
        return number * 2 + (match.range(at: 2).length > 0 ? 1 : 0)
    }
}
