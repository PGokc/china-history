import Foundation

@main struct ReaderLogicTests {
    static func main() {
        precondition(EventChronology.year("18世纪中后期") == nil)
        precondition(EventChronology.year("永乐初") == nil)
        precondition(EventChronology.year("1750年以后") == 1750)
        precondition(EventChronology.year("742—744年") == 742)
        precondition(EventChronology.year("17世纪中后期", placement: 1650) == 1650)
        precondition(EventChronology.precedes("1650年", placement: nil, id: "a", "17世纪后期", placement: 1670, id: "b"))
        precondition(EventChronology.precedes("1403年", placement: nil, id: "a", "永乐初", placement: 1403, id: "b"))
        precondition(!EventChronology.precedes("未详", placement: nil, id: "a", "1403年", placement: nil, id: "b"))
        precondition(EventChronology.precedes("贞观十九年四至五月（645）", placement: 645, id: "z", "贞观十九年六月（645）", placement: 645, id: "a"))
        precondition(EventChronology.precedes("1645年5—6月", placement: nil, id: "z", "1645年六月", placement: nil, id: "a"))
        precondition(EventChronology.precedes("1645年六月", placement: nil, id: "z", "1645年闰六月", placement: nil, id: "a"))
        precondition(EventChronology.precedes("1645年闰六月", placement: nil, id: "z", "1645年七月", placement: nil, id: "a"))
        precondition(EventChronology.precedes("贞观十九年春正月（645）", placement: 645, id: "z", "贞观十九年（645）", placement: 645, id: "a"))
        precondition(EventChronology.precedes("1645年12月", placement: nil, id: "z", "1645—1646年2月", placement: 1645, id: "a"))
        precondition(EventChronology.precedes("1645年12月", placement: nil, id: "z", "1646年正月", placement: 1645, id: "a"))
        let order = ["first", "second", "third"]
        precondition(ReadingProgress.section(positions: ["first": -650, "second": 90, "third": 900], order: order) == "first")
        precondition(ReadingProgress.section(positions: ["first": -650, "second": 25, "third": 900], order: order) == "second")
        precondition(ReadingProgress.section(positions: ["first": 300, "second": 900], order: order) == nil)
        precondition(ReadingProgress.section(positions: ["first": -2000, "second": -900, "third": -100], order: order) == "third")
        precondition(ReadingProgress.section(positions: [:], order: order) == nil)
        print("PASS: 20 chronology and reading-position regression cases")
    }
}
