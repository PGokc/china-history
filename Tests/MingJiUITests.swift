import XCTest

final class MingJiUITests: XCTestCase {
    func testV139TumuJingtaiReadingsExposeLogisticsAndResponsibility() throws {
        let app = XCUIApplication()
        app.launchArguments += ["-ui-testing"]
        app.launch()

        let search = app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 8))
        search.tap()
        let field = app.searchFields.firstMatch
        XCTAssertTrue(field.waitForExistence(timeout: 5))
        field.tap()
        field.typeText("于谦")
        let result = app.staticTexts["于谦"].firstMatch
        XCTAssertTrue(result.waitForExistence(timeout: 6))
        result.tap()
        let longRead = app.staticTexts["生平长读"]
        XCTAssertTrue(longRead.waitForExistence(timeout: 8))
        longRead.tap()
        let evidence = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "地方赈务并不是北京保卫的序章装饰")).firstMatch
        XCTAssertTrue(evidence.waitForExistence(timeout: 8))
        let attachment = XCTAttachment(screenshot: app.screenshot())
        attachment.name = "v139-yuqian-logistics"
        attachment.lifetime = .keepAlways
        add(attachment)
    }
    @MainActor func launch(_ large: Bool = false, enterFamily: Bool = true) -> XCUIApplication {
        let app = XCUIApplication(); app.launchArguments = ["--uitesting"]
        if large { app.launchArguments += ["-UIPreferredContentSizeCategoryName", "UICTContentSizeCategoryAccessibilityXXXL"] }
        app.launch(); XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        if enterFamily { app.tabBars.buttons["家族"].tap(); XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 10)) }
        return app
    }
    @MainActor func shot(_ name: String, _ app: XCUIApplication) {
        Thread.sleep(forTimeInterval: 1)
        let attachment = XCTAttachment(screenshot: app.screenshot()); attachment.name = name; attachment.lifetime = .keepAlways; add(attachment)
        let tree = XCTAttachment(string: app.debugDescription); tree.name = name + "-tree"; tree.lifetime = .keepAlways; add(tree)
    }
    @MainActor func reach(_ element: XCUIElement, in app: XCUIApplication, attempts: Int = 8) {
        for _ in 0..<attempts { if element.isHittable { return }; app.swipeUp() }
        XCTAssertTrue(element.isHittable)
    }
    @MainActor func openChapterSources(_ sectionID: String, in app: XCUIApplication) {
        let button = app.buttons["chapterSources_\(sectionID)"]
        for _ in 0..<12 {
            if button.isHittable {
                button.tap()
                return
            }
            app.swipeUp()
        }
        XCTFail("本节依据未进入可触控区域")
    }
    @MainActor func assertCompactPageEnding(_ element: XCUIElement, in app: XCUIApplication, attempts: Int = 18, file: StaticString = #filePath, line: UInt = #line) {
        reach(element, in: app, attempts: attempts)
        for _ in 0..<3 { app.swipeUp() }
        let gap = app.tabBars.firstMatch.frame.minY - element.frame.maxY
        XCTAssertGreaterThan(gap, 16, file: file, line: line)
        XCTAssertLessThan(gap, 68, file: file, line: line)
    }
    @MainActor func openArticle(in app: XCUIApplication) {
        if !app.buttons["articleEntry"].exists {
            reach(app.buttons["personHero"], in: app); app.buttons["personHero"].tap()
            XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        }
        reach(app.buttons["articleEntry"], in: app); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5))
    }
    @MainActor func testV28TimeMapFiltersAndKeepsNavigation() throws {
        let app = launch(enterFamily: false)
        app.buttons["dynasty_prehistory"].tap()
        let slider = app.sliders["historyTimeSlider"]
        XCTAssertTrue(slider.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["约公元前3000年"].exists)
        app.buttons["contemporarySites"].tap()
        XCTAssertTrue(app.buttons["contemporary_liangzhu"].exists)
        XCTAssertFalse(app.buttons["contemporary_hemudu"].exists)
        app.buttons["完成"].tap()
        slider.adjust(toNormalizedSliderPosition: 0)
        app.buttons["contemporarySites"].tap()
        XCTAssertTrue(app.buttons["contemporary_hemudu"].exists)
        XCTAssertFalse(app.buttons["contemporary_liangzhu"].exists)
        app.buttons["contemporary_hemudu"].tap()
        XCTAssertTrue(app.navigationBars["河姆渡遗址"].waitForExistence(timeout: 5))
        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.buttons["完成"].tap()
        slider.adjust(toNormalizedSliderPosition: 1)
        app.buttons["contemporarySites"].tap()
        XCTAssertTrue(app.buttons["contemporary_shimao"].exists)
        XCTAssertFalse(app.buttons["contemporary_hemudu"].exists)
        app.buttons["完成"].tap()
        for _ in 0..<3 { app.swipeDown() }
        let earlyScale = app.segmentedControls.firstMatch.buttons["远古人类"]
        XCTAssertTrue(earlyScale.isHittable)
        earlyScale.tap()
        let earlyDate = app.staticTexts["timelineDate"]
        expectation(for: NSPredicate(format: "label == %@", "距今约170万年"), evaluatedWith: earlyDate)
        waitForExpectations(timeout: 5)
        app.buttons["contemporarySites"].tap()
        XCTAssertTrue(app.buttons["contemporary_yuanmou"].waitForExistence(timeout: 5))
        app.buttons["完成"].tap()
        app.segmentedControls.firstMatch.buttons["文明起源"].tap()
        shot("v28-time-map", app)
    }
    @MainActor func testV109PrehistoryOpensOnMapAndUsesOneGroupedGuide() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_prehistory"].waitForExistence(timeout: 5))
        app.buttons["dynasty_prehistory"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["prehistoryPage"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.descendants(matching: .any)["prehistoryTimeMap"].exists)
        XCTAssertTrue(app.sliders["historyTimeSlider"].exists)
        XCTAssertFalse(app.buttons["prehistoryTimelineEntry"].exists)
        XCTAssertTrue(app.staticTexts["在时间中观察遗址"].exists)
        let navigationTop = app.navigationBars.firstMatch.frame.maxY
        let tabBarTop = app.tabBars.firstMatch.frame.minY
        let map = app.descendants(matching: .any)["prehistoryTimeMap"]
        XCTAssertGreaterThanOrEqual(map.frame.minY, navigationTop)
        XCTAssertGreaterThan(map.frame.height, 240)
        for control in [app.sliders["historyTimeSlider"], app.buttons["earlierTime"],
                        app.buttons["contemporarySites"], app.buttons["laterTime"]] {
            XCTAssertTrue(control.isHittable)
            XCTAssertLessThanOrEqual(control.frame.maxY, tabBarTop)
        }
        shot("v109-prehistory-map-first", app)

        let guide = app.staticTexts["prehistorySiteGuide"]
        reach(guide, in: app, attempts: 14)
        XCTAssertTrue(guide.exists)
        XCTAssertTrue(app.staticTexts["远古人类"].exists)
        reach(app.staticTexts["复杂聚落"], in: app, attempts: 20)
        XCTAssertTrue(app.staticTexts["定居与农业"].exists)
        XCTAssertTrue(app.staticTexts["复杂聚落"].exists)
        XCTAssertTrue(app.buttons["prehistoricGuide_shimao"].exists)
        shot("v109-prehistory-grouped-guide", app)
    }

    @MainActor func testV353DetailPagesKeepActionsAboveTheTabBar() {
        let app = launch()
        app.buttons["personHero"].tap()
        XCTAssertTrue(app.staticTexts["人物档案"].waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["庙号、年号与史料依据"].exists)
        XCTAssertFalse(app.staticTexts["皇帝"].exists)
        shot("v353-person-overview", app)
        let events = app.buttons["category_events"]
        reach(events, in: app, attempts: 10)
        events.tap()
        XCTAssertTrue(app.navigationBars["重大事件"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["eventCategory_政治"].isHittable)
        shot("v353-event-filter", app)

        app.tabBars.buttons["朝代"].tap()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("在应天建立明朝")
        let result = app.buttons["search_event_founding"]
        XCTAssertTrue(result.waitForExistence(timeout: 5))
        result.tap()
        XCTAssertTrue(app.staticTexts["发生了什么"].waitForExistence(timeout: 5))
        shot("v353-event-detail", app)

        let sources = app.buttons["资料与出处"]
        assertCompactPageEnding(sources, in: app)
        sources.tap()
        let reference = app.descendants(matching: .any)["source_ms2"].firstMatch
        reach(reference, in: app)
        app.swipeUp()
        XCTAssertTrue(reference.isHittable)
        XCTAssertLessThan(reference.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v353-event-sources", app)

        app.tabBars.buttons["遗珍"].tap()
        app.buttons["collectionFeatured"].tap()
        XCTAssertTrue(app.staticTexts["宣德青花"].waitForExistence(timeout: 5))
        shot("v353-artifact-detail", app)
        assertCompactPageEnding(sources, in: app)
        sources.tap()
        let artifactReference = app.descendants(matching: .any)["source_ewer"].firstMatch
        reach(artifactReference, in: app)
        app.swipeUp()
        XCTAssertTrue(artifactReference.isHittable)
        XCTAssertLessThan(artifactReference.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v353-artifact-sources", app)
    }

    @MainActor func testV352BrowsingUsesLayoutAndKeepsContextAvailable() {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.staticTexts["中国历史"].exists)
        XCTAssertFalse(app.staticTexts["沿年代看王朝更替，也看见并立与转折。"].exists)
        shot("v352-dynasty-index", app)

        app.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(app.staticTexts["年号 洪武"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["在位 1368—1398"].isHittable)
        shot("v352-succession-index", app)
        app.buttons["帝序说明"].tap()
        XCTAssertTrue(app.navigationBars["帝序说明"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "绍武、永历于1646年并立")).firstMatch.exists)
        app.buttons["完成"].tap()

        app.tabBars.buttons["遗珍"].tap()
        let featured = app.buttons["collectionFeatured"]
        XCTAssertTrue(featured.waitForExistence(timeout: 5))
        XCTAssertTrue(featured.label.contains("宣德青花"))
        XCTAssertFalse(app.staticTexts["器物中的工艺、生活与交流"].exists)
        shot("v352-ming-collection", app)
        featured.tap()
        XCTAssertTrue(app.staticTexts["宣德青花"].waitForExistence(timeout: 5))
        app.navigationBars.buttons.firstMatch.tap()
        app.buttons["collectionCategory_objects"].tap()
        XCTAssertTrue(app.navigationBars["器物"].waitForExistence(timeout: 5))
    }

    @MainActor func testV110FiveUserExperienceRounds() throws {
        let navigation = launch(enterFamily: false)
        navigation.buttons["dynasty_prehistory"].tap()
        XCTAssertTrue(navigation.descendants(matching: .any)["prehistoryPage"].waitForExistence(timeout: 5))
        navigation.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertEqual(navigation.buttons["dynasty_ming"].value as? String, "已选中")
        XCTAssertNotEqual(navigation.buttons["dynasty_prehistory"].value as? String, "已选中")
        navigation.terminate()

        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reach(overview.buttons["dynasty_qing"], in: overview, attempts: 14); overview.buttons["dynasty_qing"].tap()
        XCTAssertTrue(overview.staticTexts["朝代总览"].waitForExistence(timeout: 5))
        XCTAssertFalse(overview.staticTexts["dynastyDestinationsTitle"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_qing"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_qing"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_qing"].exists)
        XCTAssertLessThan(overview.staticTexts["朝代总览"].frame.minY, overview.frame.midY)
        shot("v163-dynasty-overview-without-duplicate-guide", overview)
        overview.terminate()

        let large = launch(true)
        large.buttons["personHero"].tap()
        XCTAssertTrue(large.staticTexts["personSummary"].waitForExistence(timeout: 5))
        XCTAssertFalse(large.buttons["人物简介"].exists)
        shot("v110-large-text-summary", large)
        large.terminate()

        let collection = XCUIApplication()
        collection.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        collection.launch()
        XCTAssertTrue(collection.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        collection.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(collection.staticTexts["collectionCount_ideas"].waitForExistence(timeout: 5))
        XCTAssertTrue(collection.staticTexts["collectionCount_objects"].exists)
        XCTAssertTrue(collection.staticTexts["collectionCount_tombs"].exists)
        shot("v110-collection-counts", collection)
        collection.terminate()

        let continuity = launch()
        chooseChild("biao", in: continuity)
        XCTAssertTrue(continuity.buttons["personHero"].label.contains("朱标"))
        continuity.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(continuity.buttons["succession_0"].waitForExistence(timeout: 5))
        continuity.tabBars.buttons["家族"].tap()
        XCTAssertTrue(continuity.buttons["personHero"].waitForExistence(timeout: 5))
        XCTAssertTrue(continuity.buttons["personHero"].label.contains("朱标"))
        shot("v110-family-continuity", continuity)
    }

    @MainActor func testV27DynastyMetadataAndMapLinks() throws {
        let app = launch(enterFamily: false)
        XCTAssertFalse(app.staticTexts["正在探索 · 明"].exists)
        app.buttons["dynasty_prehistory"].tap()
        shot("v27-map-overview", app)
        XCTAssertTrue(app.sliders["historyTimeSlider"].exists)
        let hemudu = app.buttons["prehistoricGuide_hemudu"]
        reach(hemudu, in: app, attempts: 14)
        shot("v27-map", app)
        hemudu.tap()
        XCTAssertTrue(app.navigationBars["河姆渡遗址"].waitForExistence(timeout: 5))
        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertEqual(app.buttons["dynasty_ming"].value as? String, "已选中")
        XCTAssertNotEqual(app.buttons["dynasty_prehistory"].value as? String, "已选中")
        shot("v27-dynasty", app)
        app.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(app.staticTexts["庙号 太祖"].exists)
        XCTAssertTrue(app.staticTexts["年号 洪武"].exists)
        XCTAssertTrue(app.staticTexts["在位 1368—1398"].exists)
        shot("v27-sequence", app)
    }

    @MainActor func testV30SuccessionUsesCompactHierarchy() throws {
        let app = launch(enterFamily: false)
        app.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(app.buttons["succession_0"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["年号 洪武"].exists)
        XCTAssertTrue(app.staticTexts["在位 1368—1398"].exists)
        XCTAssertFalse(app.staticTexts["父 → 子"].exists)

        reach(app.buttons["succession_6"], in: app, attempts: 10)
        XCTAssertTrue(app.staticTexts["年号 景泰"].exists)
        XCTAssertTrue(app.staticTexts["土木之变后入继"].exists)
        XCTAssertFalse(app.staticTexts["后世绣像"].exists)
        shot("v30-sequence-hierarchy", app)
    }

    @MainActor func testV31TombsUseGroupedTwoColumnHierarchy() throws {
        let app = launch(enterFamily: false)
        app.tabBars.buttons["遗珍"].tap()
        app.buttons["collectionCategory_tombs"].tap()
        XCTAssertTrue(app.navigationBars["帝王陵寝"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["南京"].exists)
        XCTAssertTrue(app.staticTexts["明孝陵"].exists)
        XCTAssertFalse(app.staticTexts["明孝陵（南京）"].exists)
        reach(app.buttons["tomb_di"], in: app, attempts: 5)
        XCTAssertTrue(app.staticTexts["明十三陵"].exists)
        XCTAssertTrue(app.staticTexts["长陵"].exists)
        XCTAssertTrue(app.staticTexts["朱棣"].exists)
        XCTAssertTrue(app.staticTexts["永乐"].exists)
        shot("v31-tomb-hierarchy", app)
    }
    @MainActor func testV25ReadingControls() throws {
        let app = launch(); openArticle(in: app)
        XCTAssertTrue(app.buttons["开始朗读"].isHittable)
        XCTAssertGreaterThanOrEqual(app.buttons["开始朗读"].frame.width, 44)
        app.buttons["朗读设置"].tap()
        XCTAssertTrue(app.navigationBars["朗读设置"].waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts.matching(NSPredicate(format: "label CONTAINS[c] %@", "豆包")).firstMatch.exists)
        XCTAssertFalse(app.staticTexts["备用声音"].exists)
        app.buttons["完成"].tap()
        XCTAssertTrue(app.buttons["articleContents"].isHittable)
        shot("v25-reader", app)
    }
    @MainActor func testFamilyExplorationAndFreshEntry() throws {
        let app = launch(); shot("01-family", app)
        app.buttons["relative_ma"].tap()
        XCTAssertTrue(app.buttons["personHero"].label.contains("马氏"))
        XCTAssertTrue(app.buttons["relative_biao"].exists); shot("02-mother-children",app)
        app.buttons["relative_biao"].tap()
        XCTAssertTrue(app.buttons["relative_ma"].exists)
        app.buttons["relative_yuanzhang"].tap()
        chooseChild("di", in:app)
        app.buttons["relative_gaochi"].tap()
        app.buttons["personHero"].swipeLeft()
        XCTAssertTrue(app.buttons["personHero"].label.contains("朱高煦"))
        app.buttons["personHero"].swipeRight()
        XCTAssertTrue(app.buttons["personHero"].label.contains("朱高炽"))
        app.buttons["relative_zhanji"].tap()
        app.terminate(); app.launchArguments = []; app.launch(); XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10)); app.tabBars.buttons["家族"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 10))
        let founderShown = NSPredicate(format: "label CONTAINS %@", "朱元璋")
        expectation(for: founderShown, evaluatedWith: app.buttons["personHero"])
        waitForExpectations(timeout: 3)
        app.buttons["personHero"].tap()
        XCTAssertTrue(app.buttons["portraitEntry"].waitForExistence(timeout: 5))
        app.buttons["portraitEntry"].tap(); shot("03-portrait",app)
    }
    @MainActor func testArticleAndChapterRestoration() throws {
        let app = launch(); openArticle(in: app)
        Thread.sleep(forTimeInterval:1)
        app.buttons["articleContents"].tap();app.buttons["开篇"].tap();shot("04-article",app)
        app.buttons["articleContents"].tap()
        app.buttons["1368年为什么值得单独记住"].tap();shot("05-chapter",app)
        XCTAssertEqual(app.buttons["articleContents"].value as? String, "1368年为什么值得单独记住")
        app.terminate();app.launch(); XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10)); app.tabBars.buttons["家族"].tap()
        openArticle(in: app)
        XCTAssertTrue(app.descendants(matching: .any)["resumeReadingOffer"].waitForExistence(timeout: 5))
        app.buttons["resumeReadingContinue"].tap()
        XCTAssertTrue(app.staticTexts["1368年为什么值得单独记住"].isHittable)
    }

    @MainActor func testV111ReadingChoiceLargeTitleAndSearchSuggestions() throws {
        let reader = launch(); openArticle(in: reader)
        reader.buttons["articleContents"].tap(); reader.buttons["1368年为什么值得单独记住"].tap()
        reader.navigationBars.buttons.element(boundBy: 0).tap(); openArticle(in: reader)
        XCTAssertTrue(reader.descendants(matching: .any)["resumeReadingOffer"].waitForExistence(timeout: 5))
        XCTAssertTrue(reader.buttons["resumeReadingContinue"].exists)
        XCTAssertTrue(reader.buttons["resumeReadingStartOver"].exists)
        shot("v111-reading-choice", reader)
        reader.buttons["resumeReadingStartOver"].tap()
        XCTAssertEqual(reader.buttons["articleContents"].value as? String, "开篇")
        reader.terminate()

        let large = launch(true)
        large.buttons["personHero"].tap()
        let name = large.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 5))
        XCTAssertLessThan(name.frame.height, 65)
        XCTAssertTrue(large.staticTexts["personSummary"].exists)
        shot("v111-large-person-title", large)
        large.terminate()

        let search = launch(enterFamily: false)
        search.buttons["globalSearch"].tap()
        XCTAssertTrue(search.buttons["searchSuggestion_北京人"].waitForExistence(timeout: 5))
        search.buttons["searchSuggestion_北京人"].tap()
        XCTAssertTrue(search.staticTexts["searchResultCount"].waitForExistence(timeout: 5))
        XCTAssertTrue(search.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "search_site_")).firstMatch.exists)
        shot("v111-search-suggestion", search)
    }
    @MainActor private func waitForNarrationPlayback(in app: XCUIApplication, file: StaticString = #filePath, line: UInt = #line) {
        let playing = app.buttons.matching(NSPredicate(
            format: "identifier == %@ AND label == %@", "narrationToggle", "暂停朗读"
        )).firstMatch
        XCTAssertTrue(playing.waitForExistence(timeout: 25), file: file, line: line)
    }

    @MainActor func testV12ArticleNarrationControls() throws {
        let app = launch(); openArticle(in: app)
        XCTAssertTrue(app.buttons["narrationToggle"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["narrationSettings"].exists)
        XCTAssertFalse(app.tabBars.firstMatch.exists)
        XCTAssertFalse(app.buttons["narrationPrevious"].exists)
        XCTAssertFalse(app.buttons["narrationNext"].exists)
        XCTAssertFalse(app.sliders["narrationProgress"].exists)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        app.buttons["narrationSettings"].tap()
        XCTAssertTrue(app.navigationBars["朗读设置"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["narrationSpeed_标准"].exists)
        XCTAssertEqual(app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "narrationVoice_")).count, 0)
        app.buttons["完成"].tap()
        app.buttons["narrationToggle"].tap()
        waitForNarrationPlayback(in: app)
        XCTAssertTrue(app.sliders["narrationProgress"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["narrationNext"].isHittable)
        shot("v350-reader-playing", app)
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertTrue(app.tabBars.buttons["家族"].waitForExistence(timeout: 5))
        openArticle(in: app)
        XCTAssertTrue(app.buttons["narrationToggle"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v12-article-narration", app)
    }

    @MainActor func testV85OnDemandNarrationDownloadsAndPlays() throws {
        let app = XCUIApplication()
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.tabBars.buttons["家族"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 10))
        openArticle(in: app)
        let toggle = app.buttons["narrationToggle"]
        toggle.tap()
        expectation(for: NSPredicate(format: "label == %@", "暂停朗读"), evaluatedWith: toggle)
        waitForExpectations(timeout: 30)
        let progress = app.sliders["narrationProgress"]
        XCTAssertTrue(progress.waitForExistence(timeout: 5))
        progress.adjust(toNormalizedSliderPosition: 0.45)
        toggle.tap()
        XCTAssertEqual(toggle.label, "继续朗读")
        shot("v85-on-demand-narration", app)
    }
    @MainActor func testArtifactAndTombReturnContext() throws {
        let app = launch();app.tabBars.buttons["遗珍"].tap();shot("06-objects",app)
        app.buttons["collectionCategory_objects"].tap()
        app.buttons["artifact_porcelain"].tap()
        XCTAssertTrue(app.staticTexts["观看提示"].waitForExistence(timeout:5));shot("07-object-detail",app)
        reach(app.buttons["explore_zhanji"],in:app);app.buttons["explore_zhanji"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout:5));XCTAssertTrue(app.buttons["personHero"].label.contains("朱瞻基"))
        app.navigationBars.buttons.element(boundBy:0).tap()
        XCTAssertTrue(app.buttons["explore_zhanji"].waitForExistence(timeout:5));XCTAssertTrue(app.buttons["explore_zhanji"].isHittable)
        app.navigationBars.buttons.element(boundBy:0).tap()
        app.navigationBars.buttons.element(boundBy:0).tap()
        app.buttons["collectionCategory_tombs"].tap();shot("08-tombs",app)
        app.buttons["tomb_yuanzhang"].tap();XCTAssertTrue(app.staticTexts["安葬信息"].waitForExistence(timeout:5));shot("09-tomb-detail",app)
        app.navigationBars.buttons.element(boundBy:0).tap()
        reach(app.buttons["tomb_yunwen"],in:app);app.buttons["tomb_yunwen"].tap()
        XCTAssertTrue(app.staticTexts["尚无定论"].waitForExistence(timeout:5))
    }
    @MainActor func testLargeTypeReading() throws {
        let app = launch(true);shot("10-large-family",app)
        reach(app.buttons["personHero"],in:app);app.buttons["personHero"].tap()
        XCTAssertTrue(app.buttons["portraitEntry"].waitForExistence(timeout:5));shot("11-large-person",app)
        reach(app.buttons["articleEntry"],in:app);app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout:5));shot("12-large-article",app)
    }

    @MainActor func testVerticalDragPreservesFocusedPerson() throws {
        let app = launch()
        chooseChild("di", in:app);app.buttons["relative_gaochi"].tap()
        let hero = app.buttons["personHero"]
        hero.coordinate(withNormalizedOffset: CGVector(dx:0.5,dy:0.8)).press(forDuration:0.05, thenDragTo:hero.coordinate(withNormalizedOffset:CGVector(dx:0.5,dy:0.1)))
        XCTAssertTrue(hero.label.contains("朱高炽"))
        XCTAssertFalse(app.buttons["portraitEntry"].exists)
        app.swipeDown()
        XCTAssertTrue(hero.isHittable)
    }

    @MainActor func testFiguresHaveArticlesAndReturnLinks() throws {
        let app = launch();reach(app.buttons["allAssociates"],in:app);app.buttons["allAssociates"].tap()
        reach(app.buttons["associate_lishanzhang"],in:app);app.buttons["associate_lishanzhang"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout:5));shot("13-figure",app)
        reach(app.buttons["articleEntry"],in:app);app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout:5));shot("14-figure-article",app)
        app.navigationBars.buttons.element(boundBy:0).tap()
        openAssociates(in:app);reach(app.buttons["associate_yuanzhang"],in:app);app.buttons["associate_yuanzhang"].tap()
        XCTAssertTrue(app.buttons["portraitEntry"].waitForExistence(timeout:5))
        XCTAssertTrue(app.staticTexts["洪武皇帝"].exists)
    }

    @MainActor func openEmperor(_ sequence: String, in app: XCUIApplication) {
        app.tabBars.buttons["帝序"].tap()
        reach(app.buttons["succession_" + sequence], in: app)
        app.buttons["succession_" + sequence].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 5))
    }
    @MainActor func testV3ChapterEventPersonReturn() throws {
        let app = launch(); openEmperor("5", in: app)
        shot("v3-01-yingzong-family",app)
        openArticle(in: app)
        Thread.sleep(forTimeInterval:1)
        app.buttons["articleContents"].tap();app.buttons["1449年，御驾成了俘虏"].tap()
        let links = app.buttons["chapterLinks_qizhen-3"]
        reach(links,in:app); links.tap()
        let event = app.buttons["chapterEvent_qizhen-3_v2e_tumu"]
        reach(event,in:app);shot("v3-02-chapter-links",app);event.tap()
        XCTAssertTrue(app.staticTexts["发生了什么"].waitForExistence(timeout:5))
        reach(app.buttons["explore_esen"],in:app);shot("v3-03-event-network",app);app.buttons["explore_esen"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout:5));shot("v3-04-esen",app)
        XCTAssertFalse(app.buttons["explore_esen"].exists)
        app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout:5));shot("v3-05-esen-article",app)
        app.navigationBars.buttons.element(boundBy:0).tap()
        app.navigationBars.buttons.element(boundBy:0).tap()
        XCTAssertTrue(app.buttons["explore_esen"].isHittable)
        app.navigationBars.buttons.element(boundBy:0).tap()
        XCTAssertTrue(event.isHittable)
    }
    @MainActor func testV3JingtaiConnectionsAndTomb() throws {
        let app = launch();openEmperor("6",in:app)
        app.buttons["personHero"].tap()
        reach(app.buttons["category_remains"],in:app);app.buttons["category_remains"].tap();app.buttons["tombCard"].tap()
        XCTAssertTrue(app.staticTexts["安葬信息"].waitForExistence(timeout:5));shot("v3-06-jingtai-tomb",app)
        app.navigationBars.buttons.element(boundBy:0).tap()
        app.navigationBars.buttons.element(boundBy:0).tap();openAssociates(in:app);reach(app.buttons["associate_yuqian"],in:app);app.buttons["associate_yuqian"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout:5));shot("v3-07-yuqian",app)
        XCTAssertFalse(app.buttons["explore_yuqian"].exists)
        openAssociates(in:app);reach(app.buttons["associate_jianshen"],in:app);app.buttons["associate_jianshen"].tap()
        XCTAssertTrue(app.buttons["portraitEntry"].waitForExistence(timeout:5))
        app.navigationBars.buttons.element(boundBy:0).tap()
        XCTAssertTrue(app.buttons["associate_jianshen"].isHittable)
    }
    @MainActor func testV3TempleToPeopleLoop() throws {
        let app = launch();app.tabBars.buttons["遗珍"].tap()
        reach(app.buttons["artifact_zhihua"],in:app);app.buttons["artifact_zhihua"].tap()
        XCTAssertTrue(app.staticTexts["观看提示"].waitForExistence(timeout:5));shot("v3-08-zhihua",app)
        reach(app.buttons["explore_wangzhen"],in:app);app.buttons["explore_wangzhen"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout:5));shot("v3-09-wangzhen",app)
        XCTAssertFalse(app.buttons["explore_wangzhen"].exists)
        app.navigationBars.buttons.element(boundBy:0).tap()
        XCTAssertTrue(app.buttons["explore_wangzhen"].isHittable)
        app.buttons["explore_qizhen"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout:5))
        XCTAssertTrue(app.buttons["personHero"].label.contains("朱祁镇"))
        app.navigationBars.buttons.element(boundBy:0).tap()
        XCTAssertTrue(app.buttons["explore_qizhen"].isHittable)
    }
    @MainActor func chooseChild(_ id: String, in app: XCUIApplication) {
        if app.buttons["relative_" + id].exists {
            reach(app.buttons["relative_" + id],in:app);app.buttons["relative_" + id].tap()
        } else {
            reach(app.buttons["allChildren"],in:app);app.buttons["allChildren"].tap()
            reach(app.buttons["member_" + id],in:app);app.buttons["member_" + id].tap()
        }
    }
    @MainActor func openAssociates(in app: XCUIApplication) {
        reach(app.buttons["category_relationships"],in:app);app.buttons["category_relationships"].tap()
        reach(app.buttons["allAssociates"],in:app);app.buttons["allAssociates"].tap()
    }
    @MainActor func testV4OverviewAndPrinces() throws {
        let app = launch();shot("v4-01-family",app)
        app.buttons["personHero"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout:5))
        XCTAssertTrue(app.segmentedControls.firstMatch.exists)
        XCTAssertTrue(app.buttons["category_events"].exists)
        XCTAssertTrue(app.buttons["event_founding"].exists)
        shot("v4-02-person-overview",app)
        reach(app.buttons["category_relationships"],in:app)
        app.buttons["category_relationships"].tap();shot("v4-03-relationships",app)
        app.buttons["allChildren"].tap();shot("v4-04-princes",app)
        for id in ["biao","shang","gang","di","su","bai","quan"] { XCTAssertTrue(app.buttons["member_" + id].exists) }
        app.buttons["member_shang"].tap();app.buttons["personHero"].tap()
        XCTAssertFalse(app.buttons["category_remains"].exists)
        XCTAssertFalse(app.buttons["portraitEntry"].exists)
        app.navigationBars.buttons.element(boundBy:0).tap();app.navigationBars.buttons.element(boundBy:0).tap()
        reach(app.buttons["member_bai"],in:app);app.buttons["member_bai"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout:5))
        XCTAssertTrue(app.buttons["personHero"].label.contains("朱柏"));shot("v4-05-xiang-family",app)
        app.buttons["personHero"].tap();shot("v4-06-xiang-overview",app)
        XCTAssertTrue(app.buttons["category_remains"].exists)
        app.buttons["category_relationships"].tap()
        XCTAssertTrue(app.buttons["parent_yuanzhang"].isHittable)
        app.buttons["parent_yuanzhang"].tap()
        XCTAssertTrue(app.staticTexts["朱元璋"].waitForExistence(timeout:5))
        app.navigationBars.buttons.element(boundBy:0).tap()
        app.navigationBars.buttons.element(boundBy:0).tap()
        app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout:5));shot("v4-07-xiang-article",app)
        app.navigationBars.buttons.element(boundBy:0).tap()
        reach(app.buttons["category_events"],in:app);app.buttons["category_events"].tap();shot("v4-08-xiang-events",app)
        XCTAssertGreaterThan(app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "event_")).count, 0)
        app.navigationBars.buttons.element(boundBy:0).tap()
        reach(app.buttons["category_remains"],in:app);app.buttons["category_remains"].tap()
        app.buttons["personObject_v4p_xiangcenotaph"].tap();shot("v4-16-xiang-cenotaph",app)
        XCTAssertTrue(app.staticTexts["观看提示"].exists)
    }
    @MainActor func testV4CategoriesAndSources() throws {
        let app = launch();app.buttons["personHero"].tap()
        reach(app.buttons["category_events"],in:app);app.buttons["category_events"].tap()
        reach(app.buttons["event_founding"],in:app);app.buttons["event_founding"].tap()
        XCTAssertTrue(app.staticTexts["发生了什么"].waitForExistence(timeout:5))
        app.navigationBars.buttons.element(boundBy:0).tap()
        XCTAssertTrue(app.buttons["event_founding"].isHittable)
        app.terminate(); app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout:10))
        app.tabBars.buttons["家族"].tap(); XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout:10)); app.buttons["personHero"].tap()
        reach(app.buttons["category_remains"],in:app);app.buttons["category_remains"].tap();shot("v4-09-remains",app)
        app.buttons["tombCard"].tap();XCTAssertTrue(app.staticTexts["安葬信息"].waitForExistence(timeout:5))
        app.navigationBars.buttons.element(boundBy:0).tap()
        app.navigationBars.buttons.element(boundBy:0).tap()
        reach(app.buttons["category_records"],in:app);app.buttons["category_records"].tap();shot("v4-10-records",app)
        XCTAssertTrue(app.staticTexts["年号纪年"].exists)
        app.navigationBars.buttons.element(boundBy:0).tap()
        app.swipeDown();reach(app.buttons["portraitEntry"],in:app);app.buttons["portraitEntry"].tap();shot("v4-11-portrait",app)
    }
    @MainActor func testV4LargeTypeHierarchy() throws {
        let app = launch(true);app.buttons["personHero"].tap();shot("v4-12-large-overview",app)
        reach(app.buttons["category_relationships"],in:app);shot("v4-13-large-categories",app);app.buttons["category_relationships"].tap()
        reach(app.buttons["allChildren"],in:app);app.buttons["allChildren"].tap()
        reach(app.buttons["member_bai"],in:app);shot("v4-14-large-princes",app);app.buttons["member_bai"].tap()
        app.buttons["personHero"].tap()
        reach(app.buttons["category_relationships"],in:app);app.buttons["category_relationships"].tap()
        XCTAssertTrue(app.buttons["parent_yuanzhang"].isHittable);shot("v4-15-large-parent",app)
    }

    @MainActor func testV4HistoricalPortraitLabels() throws {
        for (sequence,id,label) in [("1","yunwen","传说形象"),("6","qiyu","后世绣像"),("16","youjian","后世绣像")] {
            let app = launch();openEmperor(sequence,in:app)
            XCTAssertTrue(app.buttons["personHero"].label.contains(label))
            app.buttons["personHero"].tap()
            XCTAssertTrue(app.staticTexts[label].waitForExistence(timeout:5));shot("v4-portrait-" + id + "-overview",app)
            app.buttons["portraitEntry"].tap()
            XCTAssertTrue(app.staticTexts[label].waitForExistence(timeout:5));shot("v4-portrait-" + id + "-source",app)
            app.terminate()
        }
    }

    @MainActor func testV5DynastySelectionAndPersistence() throws {
        let app = launch(enterFamily: false)
        XCTAssertEqual(app.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        XCTAssertTrue(app.descendants(matching: .any)["dynasty_qin"].exists)
        XCTAssertTrue(app.buttons["dynasty_qin"].exists)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 14); app.buttons["dynasty_qing"].tap(); shot("v5-01-dynasties-qing", app)
        app.tabBars.buttons["家族"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["personHero"].label.contains("努尔哈赤")); shot("v5-02-qing-family", app)
        chooseChild("q_hongtaiji", in: app)
        XCTAssertTrue(app.buttons["personHero"].label.contains("皇太极"))
        app.terminate(); app.launchArguments = []; app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reach(app.buttons["dynasty_qing"], in: app, attempts: 14)
        XCTAssertEqual(app.buttons["dynasty_qing"].value as? String, "已选中")
        app.tabBars.buttons["家族"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["personHero"].label.contains("皇太极")); shot("v5-03-qing-restored", app)
    }

    @MainActor func testV8EveryDynastyOpensAnIntroduction() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_qin"], in: app, attempts: 12)
        app.buttons["dynasty_qin"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_qin"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["短暂统一与长久制度遗产"].exists)
        XCTAssertTrue(app.staticTexts["朝代总览"].exists)
        XCTAssertTrue(app.descendants(matching: .any)["territoryMap_qin"].exists)
        shot("v8-01-qin-introduction", app)
    }

    @MainActor func testV8PrehistoryMapAndSiteReading() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_prehistory"].waitForExistence(timeout: 5))
        app.buttons["dynasty_prehistory"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["prehistoryPage"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.descendants(matching: .any)["prehistoryTimeMap"].exists)
        reach(app.buttons["prehistoricGuide_hemudu"], in: app, attempts: 16)
        app.buttons["prehistoricGuide_hemudu"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["prehistorySiteDetail_hemudu"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["水湿环境保存了什么"].exists)
        XCTAssertTrue(app.staticTexts["稻作与多样食物"].exists)
        shot("v8-02-hemudu-detail", app)
    }

    @MainActor func testV5QingSequenceArticleAndTombs() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 14); app.buttons["dynasty_qing"].tap()
        app.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(app.staticTexts["从后金兴起到帝制终结，皇位传承始终与宗室、摄政和时代转折相连。努尔哈赤与皇太极属于入关前的两代统治者。"].waitForExistence(timeout: 5))
        reach(app.buttons["succession_q_5"], in: app, attempts: 14); app.buttons["succession_q_5"].tap()
        XCTAssertTrue(app.buttons["personHero"].label.contains("弘历")); app.buttons["personHero"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); shot("v5-04-qianlong-article", app)
        app.tabBars.buttons["遗珍"].tap(); app.buttons["collectionCategory_tombs"].tap()
        reach(app.buttons["tomb_q_daoguang"], in: app, attempts: 16); app.buttons["tomb_q_daoguang"].tap()
        XCTAssertTrue(app.staticTexts["安葬信息"].waitForExistence(timeout: 5)); XCTAssertTrue(app.staticTexts["慕陵"].exists); shot("v5-05-muling", app)
        app.navigationBars.buttons.element(boundBy: 0).tap()
        reach(app.buttons["tomb_q_xuantong"], in: app, attempts: 16); app.buttons["tomb_q_xuantong"].tap()
        XCTAssertTrue(app.staticTexts["特殊安葬"].waitForExistence(timeout: 5)); shot("v5-06-puyi-burial", app)
    }

    @MainActor func testV5LargeTypeDynastyAndQingOverview() throws {
        let app = launch(true, enterFamily: false); shot("v5-07-large-dynasties", app)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 18); app.buttons["dynasty_qing"].tap(); app.tabBars.buttons["家族"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 5)); app.buttons["personHero"].tap()
        XCTAssertTrue(app.buttons["category_relationships"].waitForExistence(timeout: 5)); shot("v5-08-large-qing-overview", app)
    }

    @MainActor func testV5PuyiBiologicalAndRitualLineage() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 14); app.buttons["dynasty_qing"].tap()
        app.tabBars.buttons["帝序"].tap()
        reach(app.buttons["succession_q_11"], in: app, attempts: 18); app.buttons["succession_q_11"].tap()
        XCTAssertTrue(app.buttons["personHero"].label.contains("溥仪"))
        XCTAssertTrue(app.buttons["relative_q_zaifeng"].label.contains("父亲"))
        XCTAssertTrue(app.buttons["relative_q_tongzhi"].label.contains("礼制承继"))
        XCTAssertTrue(app.buttons["relative_q_guangxu"].label.contains("礼制承继"))
        shot("v5-09-puyi-lineage", app)
        app.buttons["relative_q_zaifeng"].tap()
        XCTAssertTrue(app.buttons["personHero"].label.contains("载沣"))
        openArticle(in: app)
    }

    @MainActor func testV6TabOrderAndCategorizedMajorEvents() throws {
        let app = launch(enterFamily: false)
        XCTAssertEqual(app.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        app.tabBars.buttons["帝序"].tap()
        reach(app.buttons["succession_0"], in: app); app.buttons["succession_0"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 5)); app.buttons["personHero"].tap()
        reach(app.buttons["eventCategory_政治"], in: app)
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            let tab = app.buttons["eventCategory_\(category)"]
            XCTAssertTrue(tab.exists)
            XCTAssertTrue(tab.isHittable)
        }
        app.buttons["eventCategory_军事"].tap()
        reach(app.buttons["event_join"], in: app); XCTAssertTrue(app.buttons["event_join"].isHittable)
        app.buttons["eventCategory_文化"].tap()
        reach(app.buttons["event_advice"], in: app); XCTAssertTrue(app.buttons["event_advice"].isHittable)
        app.buttons["eventCategory_经济"].tap()
        reach(app.buttons["event_v12_hongwu_registers"], in: app)
        XCTAssertTrue(app.buttons["event_v12_hongwu_registers"].isHittable)
        reach(app.buttons["category_events"], in: app); XCTAssertTrue(app.buttons["category_events"].isHittable)
    }

    @MainActor func testV11TianqiExplosionIsSocialHistory() throws {
        let app = launch(enterFamily: false)
        openEmperor("15", in: app)
        app.buttons["personHero"].tap()
        XCTAssertTrue(app.buttons["eventCategory_社会"].waitForExistence(timeout: 5))
        app.buttons["eventCategory_社会"].tap()
        reach(app.buttons["event_v11_wanggongchang_1626"], in: app)
        XCTAssertTrue(app.buttons["event_v11_wanggongchang_1626"].label.contains("王恭厂大爆炸"))
        app.buttons["event_v11_wanggongchang_1626"].tap()
        reach(app.buttons["资料与出处"], in: app, attempts: 12); app.buttons["资料与出处"].tap()
        XCTAssertTrue(app.buttons["source_v11_dpm_wanggongchang"].waitForExistence(timeout: 5))
        shot("v37-numbered-sources", app)
    }

    @MainActor func testV8KangxiSonsAndCompactHierarchy() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 14); app.buttons["dynasty_qing"].tap()
        app.tabBars.buttons["帝序"].tap()
        reach(app.buttons["succession_q_3"], in: app, attempts: 14); app.buttons["succession_q_3"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["personHero"].label.contains("玄烨"))
        reach(app.buttons["allChildren"], in: app); XCTAssertTrue(app.buttons["allChildren"].label.contains("9位"))
        app.buttons["allChildren"].tap()
        for id in ["q_yinzhi_elder", "q_yinzhi_third", "q_yintang", "q_yine", "q_yinti"] {
            reach(app.buttons["member_\(id)"], in: app, attempts: 14)
            XCTAssertTrue(app.buttons["member_\(id)"].exists)
        }
        app.buttons["member_q_yinti"].tap()
        XCTAssertTrue(app.buttons["personHero"].label.contains("胤禵"))
        app.buttons["personHero"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["category_relationships"].exists)
        XCTAssertTrue(app.buttons["category_records"].exists)
    }

    @MainActor func testV29ZhouTopicsOpenAsLayeredReading() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_zhou"], in: app, attempts: 8)
        app.buttons["dynasty_zhou"].tap()
        XCTAssertTrue(app.buttons["zhouGuideEntry"].waitForExistence(timeout: 5))
        reach(app.buttons["zhouGuideEntry"], in: app, attempts: 10)
        app.buttons["zhouGuideEntry"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["zhouGuidePage"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["zhouPeriod_春秋"].exists)
        app.buttons["zhouPeriod_春秋"].tap()
        XCTAssertTrue(app.buttons["zhouTopic_confucius"].waitForExistence(timeout: 5))
        reach(app.buttons["zhouTopic_confucius"], in: app, attempts: 10)
        app.buttons["zhouTopic_confucius"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["eraTopic_confucius"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["仁礼不是两套分离的口号"].exists)
        shot("v29-zhou-confucius", app)
    }

    @MainActor func testV37ZhouPeriodsAndExpandedTopics() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_zhou"], in: app, attempts: 8); app.buttons["dynasty_zhou"].tap()
        reach(app.buttons["zhouGuideEntry"], in: app, attempts: 12); app.buttons["zhouGuideEntry"].tap()
        app.buttons["zhouPeriod_西周"].tap()
        XCTAssertTrue(app.buttons["zhouTopic_zhou-wu"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["zhouTopic_duke-zhou"].exists)
        app.buttons["zhouPeriod_战国"].tap()
        XCTAssertTrue(app.buttons["zhouTopic_mencius"].waitForExistence(timeout: 5))
        reach(app.buttons["zhouTopic_shang-yang"], in: app, attempts: 12)
        XCTAssertTrue(app.buttons["zhouTopic_shang-yang"].exists)
        shot("v37-zhou-guide", app)
    }

    @MainActor func testV67ZhouGuideClosesVisibleCoverageGaps() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_zhou"], in: app, attempts: 8); app.buttons["dynasty_zhou"].tap()
        reach(app.buttons["zhouGuideEntry"], in: app, attempts: 12)
        XCTAssertTrue(app.buttons["zhouGuideEntry"].label.contains("25个专题"))
        app.buttons["zhouGuideEntry"].tap()
        XCTAssertTrue(app.buttons["zhouTopic_duke-shao"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["zhouTopic_liwang-republic"].exists)
        app.buttons["zhouPeriod_春秋"].tap()
        XCTAssertTrue(app.buttons["zhouTopic_qin-mugong"].waitForExistence(timeout: 5))
        reach(app.buttons["zhouTopic_wu-yue-rivalry"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["zhouTopic_wu-yue-rivalry"].exists)
        app.buttons["zhouPeriod_战国"].tap()
        XCTAssertTrue(app.buttons["zhouTopic_suqin-zhangyi"].waitForExistence(timeout: 5))
        reach(app.buttons["zhouTopic_li-bing-dujiangyan"], in: app, attempts: 14)
        app.buttons["zhouTopic_li-bing-dujiangyan"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["eraTopic_li-bing-dujiangyan"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["活着的遗产"].exists)
        let heritageSource = app.buttons["zhouSourceKind_0"]
        reach(heritageSource, in: app, attempts: 14)
        XCTAssertTrue(heritageSource.isHittable)
        XCTAssertTrue(heritageSource.label.contains("联合国教科文组织世界遗产中心：青城山—都江堰"))
        shot("v67-zhou-dujiangyan", app)
    }

    @MainActor func testV29ZhuDiSignatureEventsStayVisible() throws {
        let app = launch(enterFamily: false)
        openEmperor("2", in: app)
        app.buttons["personHero"].tap()
        app.buttons["eventCategory_文化"].tap()
        XCTAssertTrue(app.buttons["event_v40m1_voyages_yongle"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["event_v12_yongle_dadian"].exists)
        app.buttons["eventCategory_军事"].tap()
        XCTAssertTrue(app.buttons["event_v17_yongle_mobei"].waitForExistence(timeout: 5))
        shot("v29-zhudi-events", app)
    }

    @MainActor func testV29NarrationShowsOnlyCompactMandarinVoices() throws {
        let app = launch()
        openArticle(in: app)
        app.buttons["朗读设置"].tap()
        XCTAssertTrue(app.navigationBars["朗读设置"].waitForExistence(timeout: 5))
        let voiceButtons = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "narrationVoice_"))
        XCTAssertEqual(voiceButtons.count, 0)
        XCTAssertFalse(app.staticTexts["未发现可用的中文系统声音"].exists)
        for rejected in ["Eddy", "Flo", "Grandma", "Grandpa", "Reed", "Rocko", "Sandy", "Shelley"] {
            XCTAssertFalse(app.staticTexts[rejected].exists)
        }
        XCTAssertFalse(app.staticTexts["婷婷"].exists)
        for index in 0..<voiceButtons.count {
            XCTAssertFalse(voiceButtons.element(boundBy: index).identifier.lowercased().contains("siri"))
        }
        shot("v29-narration-voices", app)
    }

    @MainActor func testV33ThoughtCollectionAndFreshFamilyTab() throws {
        let app = launch(enterFamily: false)
        app.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(app.buttons["collectionCategory_ideas"].waitForExistence(timeout: 5))
        app.buttons["collectionCategory_ideas"].tap()
        XCTAssertTrue(app.buttons["artifact_idea_wang_yangming"].waitForExistence(timeout: 5))
        app.tabBars.buttons["家族"].tap()
        XCTAssertTrue(app.buttons["personHero"].label.contains("朱元璋"))
        chooseChild("di", in: app)
        XCTAssertTrue(app.buttons["personHero"].label.contains("朱棣"))
        app.tabBars.buttons["朝代"].tap()
        app.tabBars.buttons["家族"].tap()
        XCTAssertTrue(app.buttons["personHero"].label.contains("朱元璋"))
    }

    @MainActor func testV33PersonOverviewVisual() throws {
        let app = launch()
        app.buttons["personHero"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        shot("v33-person-overview", app)
    }

    @MainActor func testV34ExpandedFamilyAndQingSuccessionLanguage() throws {
        let app = launch()
        XCTAssertTrue(app.buttons["relative_di"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["祖先"].exists)
        XCTAssertTrue(app.staticTexts["子女与承继"].exists)
        XCTAssertFalse(app.staticTexts["婚姻与后妃关系"].exists)
        shot("v34-expanded-family", app)

        app.tabBars.buttons["朝代"].tap()
        reach(app.buttons["dynasty_qing"], in: app, attempts: 18)
        app.buttons["dynasty_qing"].tap()
        XCTAssertTrue(app.navigationBars.firstMatch.waitForExistence(timeout: 5))
        app.navigationBars.buttons.element(boundBy: 0).tap()
        shot("v34-dynasty-selection", app)

        app.tabBars.buttons["家族"].tap()
        XCTAssertTrue(app.buttons["relative_q_taksi"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["第8子"].exists)
        XCTAssertTrue(app.staticTexts["第14子"].exists)
        shot("v35-qing-expanded-lineage", app)

        app.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["successionPage_qing"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["开创后金"].exists)
        XCTAssertTrue(app.staticTexts["父子相承"].exists)
        shot("v34-qing-succession", app)
    }

    @MainActor func testV36ReadingHierarchyAndKangxiRelatedPeople() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 18)
        app.buttons["dynasty_qing"].tap()
        XCTAssertTrue(app.navigationBars.firstMatch.waitForExistence(timeout: 5))
        app.navigationBars.buttons.element(boundBy: 0).tap()

        app.tabBars.buttons["帝序"].tap()
        reach(app.buttons["succession_q_3"], in: app, attempts: 14)
        shot("v36-succession-metadata", app)
        app.buttons["succession_q_3"].tap()
        app.buttons["personHero"].tap()
        XCTAssertTrue(app.staticTexts["人物档案"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["eventCategory_政治"].exists)
        XCTAssertTrue(app.buttons["eventCategory_社会"].exists)
        shot("v36-person-overview", app)

        openArticle(in: app)
        reach(app.buttons["articleFamily"], in: app, attempts: 30)
        XCTAssertGreaterThanOrEqual(
            app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "associate_")).count,
            5
        )
        XCTAssertTrue(app.buttons["articleHeritage"].exists)
        shot("v36-article-footer", app)
    }

    @MainActor func testV38PausedNarrationSettingsAndNavigation() throws {
        let app = launch(enterFamily: false)
        app.tabBars.buttons["帝序"].tap()
        app.buttons["succession_0"].tap()
        app.buttons["personHero"].tap()
        openArticle(in: app)
        let toggle = app.buttons["narrationToggle"]
        app.buttons["narrationSettings"].tap()
        XCTAssertEqual(app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "narrationVoice_")).count, 0)
        app.buttons["完成"].tap()
        toggle.tap()
        waitForNarrationPlayback(in: app)
        XCTAssertTrue(app.sliders["narrationProgress"].waitForExistence(timeout: 5))
        toggle.tap()
        XCTAssertEqual(toggle.label, "继续朗读")
        app.buttons["narrationSettings"].tap()
        app.buttons["narrationSpeed_舒缓"].tap()
        app.buttons["narrationSpeed_稍快"].tap()
        app.buttons["完成"].tap()
        XCTAssertEqual(toggle.label, "继续朗读")
        if app.buttons["narrationNext"].isEnabled { app.buttons["narrationNext"].tap() }
        XCTAssertEqual(toggle.label, "继续朗读")
        toggle.tap()
        waitForNarrationPlayback(in: app)
        app.sliders["narrationProgress"].adjust(toNormalizedSliderPosition: 0.6)
        XCTAssertEqual(toggle.label, "暂停朗读")
        shot("v38-paused-reader", app)
        toggle.tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertTrue(app.tabBars.buttons["帝序"].waitForExistence(timeout: 5))
        app.tabBars.buttons["朝代"].tap()
        app.tabBars.buttons["帝序"].tap()
        openArticle(in: app)
        XCTAssertEqual(toggle.label, "开始朗读")
    }

    @MainActor func testV38EmptyEventsOfferAvailableCategory() throws {
        let app = launch()
        app.buttons["personHero"].tap()
        reach(app.buttons["eventCategory_社会"], in: app)
        app.buttons["eventCategory_社会"].tap()
        reach(app.buttons["majorEventsAlternative"], in: app)
        XCTAssertTrue(app.staticTexts["majorEventsEmpty"].label.contains("社会"))
        XCTAssertFalse(app.buttons["category_events"].exists)
        shot("v38-empty-events", app)
        app.buttons["majorEventsAlternative"].tap()
        XCTAssertGreaterThan(app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "event_")).count, 0)
        XCTAssertFalse(app.staticTexts["majorEventsEmpty"].exists)
    }

    @MainActor func testV38CollectionHeadingsAndSourceFooter() throws {
        let app = launch(enterFamily: false)
        app.tabBars.buttons["遗珍"].tap()
        shot("v38-collection", app)
        app.buttons["collectionCategory_ideas"].tap()
        app.buttons["artifact_idea_wang_yangming"].tap()
        XCTAssertTrue(app.staticTexts["思想与变革"].exists)
        XCTAssertTrue(app.staticTexts["理解线索"].exists)
        XCTAssertFalse(app.staticTexts["器物与典籍"].exists)
        shot("v38-idea-detail", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let links = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_"))
        XCTAssertGreaterThan(links.count, 0)
        let last = links.element(boundBy: links.count - 1)
        reach(last, in: app)
        app.swipeUp()
        XCTAssertLessThanOrEqual(last.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v38-source-footer", app)
        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.buttons["collectionCategory_texts"].tap()
        app.buttons["artifact_v4p_famineherbal"].tap()
        XCTAssertTrue(app.staticTexts["典籍文书"].exists)
        reach(app.staticTexts["阅读线索"], in: app)
        XCTAssertTrue(app.staticTexts["阅读线索"].exists)
        shot("v38-text-detail", app)
    }


    @MainActor func openYongzhengFamily(_ large: Bool = false) -> XCUIApplication {
        let app = launch(large, enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 18)
        app.buttons["dynasty_qing"].tap()
        openEmperor("q_4", in: app)
        XCTAssertTrue(app.buttons["personHero"].label.contains("胤禛"))
        return app
    }

    @MainActor func testV39YongzhengSonsAndMothers() throws {
        let app = openYongzhengFamily()
        reach(app.buttons["relative_q_ulanara"], in: app)
        shot("v39-six-consorts", app)
        for id in ["q_ulanara", "q_niuhuru", "q_lishi", "q_gengshi", "q_nianshi", "q_liushi"] {
            XCTAssertTrue(app.buttons["relative_" + id].exists)
        }
        reach(app.buttons["allChildren"], in: app)
        app.swipeUp(); shot("v39-sons-overview", app)
        app.buttons["allChildren"].tap()
        for id in ["q_honghui", "q_hongyun", "q_hongshi", "q_qianlong", "q_hongzhou", "q_hongzhan", "q_hongfen", "q_fuyi", "q_fuhui", "q_fupei"] {
            reach(app.buttons["member_" + id], in: app)
        }
        shot("v39-unranked-sons", app)
        XCTAssertLessThan(app.buttons["member_q_fupei"].frame.maxY, app.tabBars.firstMatch.frame.minY)
        app.buttons["member_q_fupei"].tap()
        reach(app.buttons["personHero"], in: app)
        XCTAssertTrue(app.buttons["personHero"].label.contains("福沛"))
        XCTAssertTrue(app.buttons["relative_q_nianshi"].exists)
    }

    @MainActor func testV39HongshiReadingAndRestoredLinks() throws {
        let app = openYongzhengFamily()
        reach(app.buttons["relative_q_hongshi"], in: app)
        app.buttons["relative_q_hongshi"].tap()
        reach(app.buttons["personHero"], in: app)
        app.buttons["personHero"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        shot("v39-hongshi-overview", app)
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        app.buttons["从撤去黄带到早逝"].tap()
        let links = app.buttons["chapterLinks_q_hongshi_2"]
        reach(links, in: app, attempts: 14); links.tap()
        let event = app.buttons.matching(NSPredicate(format: "label CONTAINS %@", "弘时被撤去皇子身份")).firstMatch
        reach(event, in: app); event.tap()
        XCTAssertTrue(app.staticTexts["弘时被撤去皇子身份"].waitForExistence(timeout: 5))
        shot("v39-hongshi-event", app)
    }

    @MainActor func testV39AdoptiveParentsLargeType() throws {
        let app = openYongzhengFamily(true)
        reach(app.buttons["allChildren"], in: app, attempts: 20); app.buttons["allChildren"].tap()
        reach(app.buttons["member_q_hongzhan"], in: app, attempts: 16); app.buttons["member_q_hongzhan"].tap()
        reach(app.buttons["personHero"], in: app)
        XCTAssertTrue(app.buttons["personHero"].label.contains("弘曕"))
        for id in ["q_yinli", "q_yongzheng", "q_liushi"] {
            let parent = app.buttons["relative_" + id]
            reach(parent, in: app, attempts: 18)
            XCTAssertGreaterThan(parent.frame.width, 200)
            XCTAssertLessThanOrEqual(parent.frame.maxX, app.frame.maxX)
        }
        shot("v39-three-parents-large", app)
        XCTAssertTrue(app.buttons["allSiblings"].exists)
        app.buttons["relative_q_liushi"].tap()
        reach(app.buttons["personHero"], in: app)
        XCTAssertTrue(app.buttons["personHero"].label.contains("刘氏"))
    }

    @MainActor func testV39YongzhengCourtChapterLinks() throws {
        let app = openYongzhengFamily()
        app.buttons["personHero"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap(); app.buttons["有争议的继位"].tap()
        let links = app.buttons["chapterLinks_q-yongzheng-1"]
        reach(links, in: app); links.tap()
        let event = app.buttons.matching(NSPredicate(format: "label CONTAINS %@", "雍正帝即位")).firstMatch
        reach(event, in: app)
        XCTAssertTrue(event.isHittable)
        let person = app.buttons.matching(NSPredicate(format: "label CONTAINS %@", "隆科多")).firstMatch
        reach(person, in: app); person.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        shot("v39-longkodo-overview", app)
        openArticle(in: app)
        app.buttons["articleContents"].tap(); app.buttons["荣宠消退之后"].tap()
        shot("v39-longkodo-reading", app)
    }

    @MainActor func testV39CourtRelationshipsAndHongzhou() throws {
        let app = openYongzhengFamily()
        app.buttons["personHero"].tap()
        openAssociates(in: app)
        let brother = app.buttons["associate_q_yinti"]
        reach(brother, in: app)
        XCTAssertTrue(brother.label.contains("同母弟"))
        for id in ["q_zhangtingyu", "q_eertai", "q_niangengyao", "q_longkodo"] {
            reach(app.buttons["associate_" + id], in: app)
        }
        shot("v39-court-connections", app)
        app.buttons["associate_q_zhangtingyu"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        shot("v39-zhangtingyu-reading", app)
        app.terminate()

        let fresh = openYongzhengFamily()
        reach(fresh.buttons["relative_q_hongzhou"], in: fresh)
        fresh.buttons["relative_q_hongzhou"].tap()
        XCTAssertTrue(fresh.buttons["relative_q_gengshi"].waitForExistence(timeout: 5))
        fresh.buttons["personHero"].tap()
        reach(fresh.buttons["category_records"], in: fresh); fresh.buttons["category_records"].tap()
        XCTAssertTrue(fresh.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "1770")).firstMatch.exists)
        shot("v39-hongzhou-records", fresh)
    }

    @MainActor func testV40EveryEmperorHasReignPeople() throws {
        continueAfterFailure = false
        let app = launch(enterFamily: false)
        for dynasty in ["ming", "qing"] {
            if dynasty == "qing" {
                app.tabBars.buttons["朝代"].tap()
                reach(app.buttons["dynasty_qing"], in: app, attempts: 20)
                app.buttons["dynasty_qing"].tap()
            }
            app.tabBars.buttons["帝序"].tap()
            if dynasty == "qing" { XCTAssertTrue(app.buttons["succession_q_0"].isHittable) }
            let sequences = dynasty == "ming" ? (0...16).filter { $0 != 7 }.map(String.init) : (0...11).map { "q_\($0)" }
            for sequence in sequences {
                let row = app.buttons["succession_" + sequence]
                reach(row, in: app, attempts: 18); row.tap()
                XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 5))
                app.buttons["personHero"].tap()
                let court = app.buttons["category_court"]
                XCTAssertTrue(court.waitForExistence(timeout: 5), sequence)
                reach(court, in: app); court.tap()
                XCTAssertTrue(app.navigationBars["当朝人物"].waitForExistence(timeout: 5))
                XCTAssertGreaterThanOrEqual(app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "court_")).count, 2, sequence)
                if ["3", "9", "14", "q_2", "q_6", "q_10", "q_11"].contains(sequence) { shot("v40-court-" + sequence, app) }
                for _ in 0..<3 { app.navigationBars.buttons.element(boundBy: 0).tap() }
            }
        }
    }

    @MainActor func testV40ShortReignKeepsEarlierLifeSeparate() throws {
        let app = launch(enterFamily: false)
        openEmperor("14", in: app); app.buttons["personHero"].tap()
        reach(app.buttons["eventCategory_政治"], in: app); app.buttons["eventCategory_政治"].tap()
        reach(app.buttons["category_events"], in: app); app.buttons["category_events"].tap()
        XCTAssertTrue(app.staticTexts["eventTimeScope"].label.contains("1620"))
        XCTAssertFalse(app.buttons["event_v2l_crown"].exists)
        XCTAssertFalse(app.buttons["event_v2l_tingji"].exists)
        let earlier = app.buttons["lifetimeEvents"]
        reach(earlier, in: app, attempts: 12)
        shot("v40-taichang-reign-events", app)
        earlier.tap()
        XCTAssertTrue(app.navigationBars["生平相关事件"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["eventTimeScope"].label.contains("生平"))
        reach(app.buttons["event_v2l_crown"], in: app)
        XCTAssertTrue(app.buttons["event_v2l_tingji"].exists)
        shot("v40-taichang-life-events", app)
    }

    @MainActor func testV40XuantongExcludesManchukuoFromReign() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 20); app.buttons["dynasty_qing"].tap()
        openEmperor("q_11", in: app); app.buttons["personHero"].tap()
        reach(app.buttons["eventCategory_政治"], in: app); app.buttons["eventCategory_政治"].tap()
        reach(app.buttons["category_events"], in: app); app.buttons["category_events"].tap()
        XCTAssertFalse(app.buttons["event_qev_manchukuo_1932"].exists)
        let lifetime = app.buttons["lifetimeEvents"]
        reach(lifetime, in: app); lifetime.tap()
        XCTAssertTrue(app.navigationBars["生平相关事件"].waitForExistence(timeout: 5))
        reach(app.buttons["event_qev_manchukuo_1932"], in: app, attempts: 14)
        shot("v40-xuantong-life-events", app)
    }

    @MainActor func testV40LargeTypeCourtToPersonAndArticle() throws {
        let app = launch(true, enterFamily: false)
        openEmperor("3", in: app); app.buttons["personHero"].tap()
        reach(app.buttons["category_court"], in: app); app.buttons["category_court"].tap()
        let person = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "court_")).firstMatch
        reach(person, in: app); shot("v40-court-large", app); person.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v40-court-article-large", app)
    }
    @MainActor func testV40QingPersonChapterEventAndSources() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 20); app.buttons["dynasty_qing"].tap()
        openEmperor("q_7", in: app); app.buttons["personHero"].tap()
        reach(app.buttons["category_court"], in: app); app.buttons["category_court"].tap()
        reach(app.buttons["court_q_linzexu"], in: app); app.buttons["court_q_linzexu"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap(); app.buttons["广东禁烟与战争转折"].tap()
        let links = app.buttons["chapterLinks_v40q_linzexu_2"]
        reach(links, in: app, attempts: 14); links.tap()
        let event = app.buttons.matching(NSPredicate(format: "label CONTAINS %@", "林则徐主持虎门销烟")).firstMatch
        reach(event, in: app); event.tap()
        XCTAssertTrue(app.staticTexts["林则徐主持虎门销烟"].waitForExistence(timeout: 5))
        shot("v40-humen-event", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app, attempts: 14); sources.tap()
        let source = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).firstMatch
        reach(source, in: app); app.swipeUp()
        XCTAssertTrue(source.isHittable)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v40-humen-source-footer", app)
    }

    @MainActor func testV41ThoughtTopicLinksToItsAuthor() throws {
        let app = launch(enterFamily: false)
        app.tabBars.buttons["遗珍"].tap(); app.buttons["collectionCategory_ideas"].tap()
        app.buttons["artifact_idea_wang_yangming"].tap()
        let author = app.buttons["explore_m40_wangshouren"]
        reach(author, in: app, attempts: 14); shot("v41-yangming-topic-people", app); author.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v41-yangming-author-reader", app)
    }

    @MainActor func testV41MedicalTextToAuthor() throws {
        let app = launch(enterFamily: false)
        app.tabBars.buttons["遗珍"].tap(); app.buttons["collectionCategory_texts"].tap()
        let book = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@ AND label CONTAINS %@", "artifact_", "本草纲目")).firstMatch
        reach(book, in: app, attempts: 18); book.tap()
        shot("v41-bencao-text", app)
        let author = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@ AND label CONTAINS %@", "explore_", "李时珍")).firstMatch
        reach(author, in: app, attempts: 14); author.tap()
        openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v41-lishizhen-reader", app)
        let articleHeritage = app.buttons["articleHeritage"]
        reach(articleHeritage, in: app, attempts: 20)
        XCTAssertTrue(articleHeritage.label.contains("相关遗珍"))
        XCTAssertFalse(articleHeritage.label.contains("陵寝"))
        shot("v42-author-article-footer", app)
        app.navigationBars.buttons.element(boundBy: 0).tap()
        let heritage = app.buttons["category_remains"]
        reach(heritage, in: app)
        XCTAssertTrue(heritage.label.contains("相关遗珍"))
        XCTAssertFalse(heritage.label.contains("陵寝"))
        heritage.tap()
        let relatedBook = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@ AND label CONTAINS %@", "personObject_", "本草纲目")).firstMatch
        reach(relatedBook, in: app); relatedBook.tap()
        shot("v41-lishizhen-back-to-book", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app, attempts: 14); sources.tap()
        let entries = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_"))
        XCTAssertGreaterThan(entries.count, 0)
        let lastSource = entries.element(boundBy: entries.count - 1)
        reach(lastSource, in: app, attempts: 16); app.swipeUp()
        XCTAssertLessThanOrEqual(lastSource.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v41-bencao-source-footer", app)
    }

    @MainActor func testV41ExpandedQingCourtToNavalFigure() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 20); app.buttons["dynasty_qing"].tap()
        openEmperor("q_10", in: app); app.buttons["personHero"].tap()
        reach(app.buttons["category_court"], in: app); app.buttons["category_court"].tap()
        let person = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@ AND label CONTAINS %@", "court_", "丁汝昌")).firstMatch
        reach(person, in: app, attempts: 16); shot("v41-guangxu-expanded-court", app); person.tap()
        openArticle(in: app); shot("v41-dingruchang-reader", app)
    }

    @MainActor func testV41LargeTypeReformTopicToLiang() throws {
        let app = launch(true, enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 25); app.buttons["dynasty_qing"].tap()
        app.tabBars.buttons["遗珍"].tap()
        reach(app.buttons["collectionCategory_ideas"], in: app); app.buttons["collectionCategory_ideas"].tap()
        reach(app.buttons["artifact_idea_qing_reform"], in: app, attempts: 16); app.buttons["artifact_idea_qing_reform"].tap()
        let person = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@ AND label CONTAINS %@", "explore_", "梁启超")).firstMatch
        reach(person, in: app, attempts: 24); shot("v41-liang-topic-large", app); person.tap()
        openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v41-liang-reader-large", app)
    }

    @MainActor func reachReadingLink(_ element: XCUIElement, in app: XCUIApplication) {
        for _ in 0..<24 {
            if element.isHittable { return }
            let above = element.exists && element.frame.midY < app.frame.height * 0.3
            let start = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: above ? 0.4 : 0.65))
            let end = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: above ? 0.65 : 0.4))
            start.press(forDuration: 0.05, thenDragTo: end)
        }
        XCTAssertTrue(element.isHittable)
    }

    @MainActor func testV42HongzhiScholarAndChapterEvent() throws {
        let app = launch(enterFamily: false)
        openEmperor("9", in: app); app.buttons["personHero"].tap()
        reach(app.buttons["category_court"], in: app); app.buttons["category_court"].tap()
        let person = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@ AND label CONTAINS %@", "court_", "丘濬")).firstMatch
        reach(person, in: app, attempts: 16); shot("v42-hongzhi-court", app); person.tap()
        openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v42-qiu-reader", app)
        let links = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "chapterLinks_")).firstMatch
        reachReadingLink(links, in: app); links.tap()
        let event = app.buttons.matching(NSPredicate(format: "label CONTAINS %@", "大藤峡战争")).firstMatch
        reachReadingLink(event, in: app); event.tap()
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app, attempts: 16); sources.tap()
        let entries = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_"))
        XCTAssertGreaterThan(entries.count, 0)
        let last = entries.element(boundBy: entries.count - 1)
        reach(last, in: app, attempts: 16); app.swipeUp()
        XCTAssertLessThanOrEqual(last.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v42-ming-event-sources", app)
    }

    @MainActor func testV42KangxiRiverOfficialsLargeType() throws {
        let app = launch(true, enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 25); app.buttons["dynasty_qing"].tap()
        openEmperor("q_3", in: app); app.buttons["personHero"].tap()
        reach(app.buttons["category_court"], in: app, attempts: 16); app.buttons["category_court"].tap()
        let person = app.buttons["court_q_jinfu"]
        reach(person, in: app, attempts: 20); shot("v42-kangxi-court-large", app); person.tap()
        openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v42-jinfu-reader-large", app)
    }

    @MainActor func testV42JiaqingHasSongyun() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_qing"], in: app, attempts: 20); app.buttons["dynasty_qing"].tap()
        openEmperor("q_6", in: app); app.buttons["personHero"].tap()
        reach(app.buttons["category_court"], in: app); app.buttons["category_court"].tap()
        let person = app.buttons["court_q_songyun"]
        reach(person, in: app, attempts: 16); shot("v42-jiaqing-court", app); person.tap()
        openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v42-songyun-reader", app)
        let chapter = app.buttons["chapterLinks_v42q_songyun_2"]
        reachReadingLink(chapter, in: app); chapter.tap()
        let event = app.buttons.matching(NSPredicate(format: "label CONTAINS %@", "松筠推动伊犁开渠与旗屯试种")).firstMatch
        reachReadingLink(event, in: app); event.tap()
        XCTAssertTrue(app.buttons["资料与出处"].waitForExistence(timeout: 5))
        shot("v42-ili-canals-event", app)
    }

    @MainActor func selectDynastyV43(_ id: String, in app: XCUIApplication) {
        let button = app.buttons["dynasty_" + id]
        reachReadingLink(button, in: app); button.tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_" + id].waitForExistence(timeout: 5))
    }

    @MainActor func testV43NewDynastiesHaveWorkingTabsAndPersist() throws {
        let values = [("tang", "t_0", "唐朝帝序"), ("song_liao_xia_jin", "s_0", "宋代帝序"), ("yuan", "y_0", "元朝帝序")]
        for (dynasty, first, title) in values {
            let app = launch(enterFamily: false)
            selectDynastyV43(dynasty, in: app)
            let entry = app.buttons["dynastySequence_" + dynasty]
            reachReadingLink(entry, in: app); shot("v43-overview-" + dynasty, app); entry.tap()
            XCTAssertTrue(app.navigationBars[title].waitForExistence(timeout: 5))
            XCTAssertTrue(app.buttons["succession_" + first].exists)
            shot("v43-sequence-" + dynasty, app)
            app.tabBars.buttons["家族"].tap()
            XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 5))
            shot("v43-family-" + dynasty, app)
            app.tabBars.buttons["遗珍"].tap()
            XCTAssertGreaterThan(app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "collectionCategory_")).count, 0)
            shot("v43-collection-" + dynasty, app)
            if dynasty == "yuan" { XCTAssertFalse(app.buttons["collectionCategory_tombs"].exists) }
            XCTAssertEqual(app.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
            app.terminate()
        }
        let persisted = XCUIApplication(); persisted.launchArguments = []; persisted.launch()
        persisted.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(persisted.buttons["succession_y_0"].waitForExistence(timeout: 5))
        XCTAssertFalse(persisted.buttons["succession_0"].exists)
    }

    @MainActor func testV43TangRestorationsAndWuZhouReader() throws {
        let app = launch(enterFamily: false)
        selectDynastyV43("tang", in: app); app.tabBars.buttons["帝序"].tap()
        reachReadingLink(app.buttons["succession_t_3"], in: app)
        XCTAssertEqual(app.staticTexts["successionEra_t_3"].label, "年号 嗣圣")
        reachReadingLink(app.buttons["succession_t_6"], in: app)
        XCTAssertEqual(app.staticTexts["successionEra_t_6"].label, "年号 神龙、景龙")
        reachReadingLink(app.buttons["succession_t_5"], in: app)
        XCTAssertTrue(app.staticTexts["successionReign_t_5"].label.contains("武周"))
        XCTAssertEqual(app.staticTexts["successionTemple_t_5"].label, "无庙号")
        shot("v43-wuzhou-restorations", app)
        app.buttons["succession_t_5"].tap(); app.buttons["personHero"].tap()
        reachReadingLink(app.buttons["category_court"], in: app); app.buttons["category_court"].tap()
        XCTAssertGreaterThanOrEqual(app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "court_")).count, 2)
        shot("v43-wuzhou-people", app)
        app.navigationBars.buttons.element(boundBy: 0).tap(); openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v43-wuzhou-reader", app)
    }

    @MainActor func testV45TangAndSongImperialPortraits() throws {
        let tang = launch(enterFamily: false)
        let tangDynasty = tang.buttons["dynasty_tang"]
        reachReadingLink(tangDynasty, in: tang); tangDynasty.tap()
        tang.navigationBars.buttons.element(boundBy: 0).tap()
        tang.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(tang.buttons["succession_t_0"].waitForExistence(timeout: 5))
        shot("v45-tang-sequence-portraits", tang)
        tang.buttons["succession_t_0"].tap()
        XCTAssertTrue(tang.buttons["personHero"].label.contains("后世宫廷像"))
        tang.buttons["personHero"].tap()
        XCTAssertTrue(tang.buttons["portraitEntry"].waitForExistence(timeout: 5))
        tang.buttons["portraitEntry"].tap()
        XCTAssertTrue(tang.staticTexts["后世宫廷像"].waitForExistence(timeout: 5))
        shot("v45-tang-gaozu-portrait", tang)
        tang.terminate()

        let song = launch(enterFamily: false)
        let songDynasty = song.buttons["dynasty_song_liao_xia_jin"]
        reachReadingLink(songDynasty, in: song); songDynasty.tap()
        song.navigationBars.buttons.element(boundBy: 0).tap()
        song.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(song.buttons["succession_s_0"].waitForExistence(timeout: 5))
        shot("v45-song-sequence-portraits", song)
        song.buttons["succession_s_0"].tap()
        XCTAssertTrue(song.buttons["personHero"].label.contains("南薰殿旧藏"))
        song.buttons["personHero"].tap()
        XCTAssertTrue(song.buttons["portraitEntry"].waitForExistence(timeout: 5))
        song.buttons["portraitEntry"].tap()
        XCTAssertTrue(song.staticTexts["南薰殿旧藏"].waitForExistence(timeout: 5))
        shot("v45-song-taizu-portrait", song)
    }

    @MainActor func testV43SongAdoptiveFatherAndParallelRuler() throws {
        let app = launch(enterFamily: false)
        selectDynastyV43("song_liao_xia_jin", in: app)
        openEmperor("s_10", in: app)
        shot("v43-song-adoption", app)
        let adoptive = app.buttons.matching(NSPredicate(format: "label CONTAINS %@", "嗣父")).firstMatch
        XCTAssertTrue(adoptive.exists)
        app.buttons["personHero"].tap()
        reachReadingLink(app.buttons["category_relationships"], in: app); app.buttons["category_relationships"].tap()
        XCTAssertTrue(app.buttons["parent_s_gaozong"].exists)
        XCTAssertTrue(app.buttons["parent_s_gaozong"].label.contains("嗣父"))
        shot("v43-song-parent-records", app)
        app.buttons["parent_s_gaozong"].tap()
        reachReadingLink(app.buttons["category_relationships"], in: app); app.buttons["category_relationships"].tap()
        reachReadingLink(app.buttons["allChildren"], in: app); app.buttons["allChildren"].tap()
        let son = app.buttons["member_s_xiaozong"]
        XCTAssertTrue(son.waitForExistence(timeout: 5))
        XCTAssertTrue(son.label.contains("嗣子"))
        shot("v43-song-adopted-son", app)
        let fresh = launch(enterFamily: false)
        selectDynastyV43("song_liao_xia_jin", in: fresh); openEmperor("s_2", in: fresh); fresh.buttons["personHero"].tap()
        reachReadingLink(fresh.buttons["category_court"], in: fresh); fresh.buttons["category_court"].tap()
        let ruler = fresh.buttons["court_s_liao_shengzong"]
        reachReadingLink(ruler, in: fresh); ruler.tap(); openArticle(in: fresh)
        XCTAssertEqual(fresh.buttons["narrationToggle"].label, "开始朗读")
        shot("v43-liao-contemporary-reader", fresh)
    }

    @MainActor func testV43YuanLargeTypeAndShortReign() throws {
        let app = launch(true, enterFamily: false)
        selectDynastyV43("yuan", in: app); openEmperor("y_0", in: app); app.buttons["personHero"].tap()
        openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v43-kublai-reader-large", app)
        let links = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "chapterLinks_")).firstMatch
        reachReadingLink(links, in: app); links.tap(); shot("v43-yuan-chapter-links-large", app)
        let fresh = launch(enterFamily: false)
        selectDynastyV43("yuan", in: fresh); openEmperor("y_10", in: fresh); fresh.buttons["personHero"].tap()
        reachReadingLink(fresh.buttons["category_court"], in: fresh); fresh.buttons["category_court"].tap()
        XCTAssertGreaterThanOrEqual(fresh.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "court_")).count, 2)
        shot("v43-yuan-short-reign", fresh)
    }

    @MainActor func testV43MingQingThoughtAuthorsAndSources() throws {
        let app = launch(enterFamily: false)
        selectDynastyV43("qing", in: app); app.tabBars.buttons["遗珍"].tap()
        app.buttons["collectionCategory_ideas"].tap()
        let topic = app.buttons["artifact_idea_qing_jingshi"]
        reachReadingLink(topic, in: app); topic.tap()
        let author = app.buttons["explore_q_huangzongxi"]
        reachReadingLink(author, in: app); shot("v43-qing-thought-authors", app); author.tap(); openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v43-huangzongxi-reader", app)
        let chapter = app.buttons["chapterLinks_q_huangzongxi_2"]
        reachReadingLink(chapter, in: app); chapter.tap()
        let event = app.buttons.matching(NSPredicate(format: "label CONTAINS %@", "《明夷待访录》的政治追问")).firstMatch
        reachReadingLink(event, in: app); event.tap()
        let sources = app.buttons["资料与出处"]
        reachReadingLink(sources, in: app); sources.tap()
        let source = app.buttons["source_v43mq_mingyi"]
        reachReadingLink(source, in: app); app.swipeUp()
        XCTAssertLessThanOrEqual(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v43-mingyi-sources", app)
    }

    @MainActor func testV43QingAdoptedSonUsesRelationshipLabel() throws {
        let app = openYongzhengFamily()
        reachReadingLink(app.buttons["relative_q_hongzhan"], in: app); app.buttons["relative_q_hongzhan"].tap()
        reachReadingLink(app.buttons["relative_q_yinli"], in: app); app.buttons["relative_q_yinli"].tap()
        let child = app.buttons["relative_q_hongzhan"]
        reachReadingLink(child, in: app)
        XCTAssertTrue(child.label.hasPrefix("嗣子"))
        XCTAssertFalse(child.label.hasPrefix("第6子"))
        shot("v43-qing-adopted-son", app)
    }

    @MainActor func testV43TangLiteratureAndTranslation() throws {
        for (object, person) in [("v43t_jiangjinjiu_object", "t_libai"), ("v43t_xiyuji_object", "t_xuanzang")] {
            let app = launch(enterFamily: false)
            selectDynastyV43("tang", in: app); app.tabBars.buttons["遗珍"].tap()
            app.buttons["collectionCategory_texts"].tap()
            let topic = app.buttons["artifact_" + object]
            reachReadingLink(topic, in: app); topic.tap()
            let author = app.buttons["explore_" + person]
            reachReadingLink(author, in: app); shot("v43-topic-" + person, app); author.tap()
            openArticle(in: app)
            XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
            shot("v43-reader-" + person, app)
            app.terminate()
        }
    }

    @MainActor func testV43ExpandedHeritageSources() throws {
        let topics = [("song_liao_xia_jin", "texts", "v43s_mengxi"), ("yuan", "ideas", "v43y_phagpa_letters"), ("tang", "objects", "v43t_gold_tablet")]
        for (dynasty, category, object) in topics {
            let app = launch(enterFamily: false)
            selectDynastyV43(dynasty, in: app); app.tabBars.buttons["遗珍"].tap()
            app.buttons["collectionCategory_" + category].tap()
            let topic = app.buttons["artifact_" + object]
            reachReadingLink(topic, in: app); topic.tap()
            shot("v43-heritage-" + object, app)
            let disclosure = app.buttons["资料与出处"]
            reachReadingLink(disclosure, in: app); disclosure.tap()
            let source = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).firstMatch
            reachReadingLink(source, in: app); app.swipeUp()
            XCTAssertTrue(source.exists)
            XCTAssertLessThanOrEqual(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
            shot("v43-heritage-sources-" + object, app)
            app.terminate()
        }
    }

    @MainActor func testV44ReaderFooterHasNoEmptyExploration() throws {
        let app = launch()
        app.buttons["personHero"].tap()
        reachReadingLink(app.buttons["category_court"], in: app); app.buttons["category_court"].tap()
        reachReadingLink(app.buttons["court_lishanzhang"], in: app); app.buttons["court_lishanzhang"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap(); app.buttons["史书里也留下了质问"].tap()
        for _ in 0..<5 { app.swipeUp() }
        XCTAssertFalse(app.staticTexts["继续探索"].exists)
        let sources = app.buttons["资料与出处"]
        XCTAssertTrue(sources.isHittable)
        XCTAssertLessThanOrEqual(sources.frame.maxY, app.buttons["narrationToggle"].frame.minY)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v44-round1-reader-footer", app)
        sources.tap()
        let source = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).firstMatch
        reachReadingLink(source, in: app); app.swipeUp()
        XCTAssertGreaterThanOrEqual(source.frame.height, 44 - 0.01)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY)
        shot("v44-round3-source-touch-target", app)
    }

    @MainActor func testV44OpeningResetsProgressAndNarration() throws {
        let app = launch(); openArticle(in: app)
        let menu = app.buttons["articleContents"]
        menu.tap(); app.buttons["1368年为什么值得单独记住"].tap()
        XCTAssertEqual(menu.value as? String, "1368年为什么值得单独记住")
        app.buttons["narrationToggle"].tap()
        waitForNarrationPlayback(in: app)
        menu.tap(); app.buttons["开篇"].tap()
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        XCTAssertEqual(menu.value as? String, "开篇")
        shot("v44-round2-opening", app)
        app.navigationBars.buttons.element(boundBy: 0).tap(); openArticle(in: app)
        XCTAssertEqual(menu.value as? String, "开篇")
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        app.buttons["narrationToggle"].tap()
        waitForNarrationPlayback(in: app)
        XCTAssertTrue(app.buttons["narrationPrevious"].exists)
        XCTAssertFalse(app.buttons["narrationPrevious"].isEnabled)
        XCTAssertEqual(menu.value as? String, "一场饥荒之后")
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertTrue(app.tabBars.buttons["家族"].waitForExistence(timeout: 5))
        openArticle(in: app)
        XCTAssertEqual(app.buttons["narrationToggle"].label, "开始朗读")
        shot("v44-round2-no-autoplay", app)
    }

    @MainActor func testV44LargeReaderSourcesAndDisabledControls() throws {
        let app = launch(true)
        app.buttons["personHero"].tap()
        reachReadingLink(app.buttons["category_court"], in: app); app.buttons["category_court"].tap()
        reachReadingLink(app.buttons["court_lishanzhang"], in: app); app.buttons["court_lishanzhang"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap(); app.buttons["开篇"].tap()
        XCTAssertFalse(app.buttons["narrationPrevious"].exists)
        XCTAssertFalse(app.buttons["narrationNext"].exists)
        XCTAssertEqual(app.buttons["narrationToggle"].value as? String, "在战场背后组织胜利")
        shot("v44-round3-large-reader", app)
        app.buttons["articleContents"].tap()
        reachReadingLink(app.buttons["史书里也留下了质问"], in: app)
        shot("v44-round3-large-contents", app)
        app.buttons["史书里也留下了质问"].tap()
        let sources = app.buttons["资料与出处"]
        reachReadingLink(sources, in: app)
        app.swipeUp()
        XCTAssertLessThanOrEqual(sources.frame.maxY, app.buttons["narrationToggle"].frame.minY)
        sources.coordinate(withNormalizedOffset: CGVector(dx: 0.25, dy: 0.5)).tap()
        let source = app.descendants(matching: .any)["source_v2f_ms127"]
        guard source.waitForExistence(timeout: 5) else {
            shot("v44-round3-large-source-missing", app)
            return XCTFail("正文末尾的资料链接未展开")
        }
        reachReadingLink(source, in: app); app.swipeUp()
        XCTAssertGreaterThanOrEqual(source.frame.height, 44 - 0.01)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY)
        XCTAssertFalse(app.staticTexts["继续探索"].exists)
        shot("v44-round3-large-source-footer", app)
    }

    @MainActor func testV44PeriodEventsKeepChronologicalPlacement() throws {
        let app = launch(enterFamily: false)
        selectDynastyV43("qing", in: app); openEmperor("q_2", in: app)
        app.buttons["personHero"].tap()
        reachReadingLink(app.buttons["eventCategory_政治"], in: app); app.buttons["eventCategory_政治"].tap()
        reachReadingLink(app.buttons["category_events"], in: app); app.buttons["category_events"].tap()
        let ids = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "event_")).allElementsBoundByIndex.map(\.identifier)
        let early = try XCTUnwrap(ids.firstIndex(of: "event_v43mq_zheng_split"))
        let period = try XCTUnwrap(ids.firstIndex(of: "event_v43mq_wang_yongli"))
        let later = try XCTUnwrap(ids.firstIndex(of: "event_qev_shunzhi_regency_end_1651"))
        XCTAssertLessThan(early, period)
        XCTAssertLessThan(period, later)
        XCTAssertTrue(app.buttons["event_v43mq_wang_yongli"].label.contains("17世纪中叶"))
        shot("v44-period-event-order", app)
    }

    @MainActor func testV46ExpandedImperialReadingAcrossDynasties() throws {
        let cases = [
            ("tang", "t_18", "会昌政策既有军事面，也有社会代价"),
            ("song_liao_xia_jin", "s_13", "从史弥远执政到蒙古战争"),
            ("yuan", "y_5", "晋王体系进入中央之后")
        ]
        for (dynasty, sequence, sectionTitle) in cases {
            let app = XCUIApplication()
            app.launchArguments = ["--uitesting", "--ui-dynasty", dynasty]
            app.launch()
            XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
            openEmperor(sequence, in: app)
            app.buttons["personHero"].tap()
            openArticle(in: app)
            app.buttons["articleContents"].tap()
            let section = app.buttons[sectionTitle]
            reachReadingLink(section, in: app)
            XCTAssertTrue(section.isHittable)
            section.tap()
            XCTAssertEqual(app.buttons["articleContents"].value as? String, sectionTitle)
            shot("v46-expanded-" + dynasty, app)
            app.terminate()
        }
    }

    @MainActor func testV47SocialHistoryAndMaterialCulturePaths() throws {
        let song = XCUIApplication()
        song.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        song.launch()
        XCTAssertTrue(song.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        song.tabBars.buttons["遗珍"].tap()
        song.buttons["collectionCategory_texts"].tap()
        let yingzao = song.buttons["artifact_v47s_yingzao_book"]
        reachReadingLink(yingzao, in: song); yingzao.tap()
        let lijie = song.buttons["explore_s_lijie"]
        reachReadingLink(lijie, in: song); lijie.tap()
        openArticle(in: song)
        song.buttons["articleContents"].tap()
        let evidence = song.buttons["规范文本与真实建筑之间，仍要保留距离"]
        reachReadingLink(evidence, in: song); evidence.tap()
        XCTAssertEqual(song.buttons["articleContents"].value as? String, "规范文本与真实建筑之间，仍要保留距离")
        shot("v47-lijie-reader", song)
        song.terminate()

        let society = XCUIApplication()
        society.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        society.launch()
        XCTAssertTrue(society.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        openEmperor("s_3", in: society)
        society.buttons["personHero"].tap()
        openArticle(in: society)
        society.buttons["articleContents"].tap()
        let river = society.buttons["河患与救济，检验的是长期治理"]
        reachReadingLink(river, in: society); river.tap()
        XCTAssertEqual(society.buttons["articleContents"].value as? String, "河患与救济，检验的是长期治理")
        shot("v47-song-social-history", society)
        society.terminate()

        let yuan = XCUIApplication()
        yuan.launchArguments = ["--uitesting", "--ui-dynasty", "yuan"]
        yuan.launch()
        XCTAssertTrue(yuan.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        yuan.tabBars.buttons["遗珍"].tap()
        yuan.buttons["collectionCategory_objects"].tap()
        let blueWhite = yuan.buttons["artifact_v47y_bluewhite"]
        reachReadingLink(blueWhite, in: yuan); blueWhite.tap()
        XCTAssertTrue(yuan.staticTexts["观看提示"].waitForExistence(timeout: 5))
        shot("v47-yuan-blue-white", yuan)
        let sources = yuan.buttons["资料与出处"]
        reach(sources, in: yuan, attempts: 12); sources.tap()
        let blueWhiteSource = yuan.buttons["source_v47y_dpm_bluewhite"]
        reach(blueWhiteSource, in: yuan, attempts: 8)
        XCTAssertTrue(blueWhiteSource.isHittable)
        yuan.swipeUp()
        shot("v47-yuan-source-bottom", yuan)
    }

    @MainActor func testV48QinCompleteHistoryPaths() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "qin"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_qin"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.buttons["succession_qin_0"].exists)
        XCTAssertTrue(sequence.buttons["succession_qin_1"].exists)
        XCTAssertFalse(sequence.staticTexts["子婴"].exists)
        XCTAssertFalse(sequence.staticTexts["庙号 始皇帝"].exists)
        shot("v48-qin-sequence", sequence)
        sequence.buttons["succession_qin_0"].tap()
        sequence.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(sequence.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: sequence)
        XCTAssertTrue(sequence.buttons["articleContents"].exists)
        shot("v48-qin-shihuang-reader", sequence)
        sequence.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "qin"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_texts"].tap()
        let slips = heritage.buttons["artifact_v48q_shuihudi"]
        reachReadingLink(slips, in: heritage); slips.tap()
        XCTAssertTrue(heritage.staticTexts["法律、官吏工作与个人编年"].waitForExistence(timeout: 5))
        let xi = heritage.buttons["explore_qin_xi"]
        reachReadingLink(xi, in: heritage); xi.tap()
        XCTAssertTrue(heritage.buttons["articleEntry"].waitForExistence(timeout: 5))
        shot("v48-qin-slips-to-clerk", heritage)
        heritage.terminate()

        let tomb = XCUIApplication()
        tomb.launchArguments = ["--uitesting", "--ui-dynasty", "qin"]
        tomb.launch()
        XCTAssertTrue(tomb.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        tomb.tabBars.buttons["遗珍"].tap()
        tomb.buttons["collectionCategory_tombs"].tap()
        XCTAssertTrue(tomb.buttons["tomb_qin_shihuang"].waitForExistence(timeout: 5))
        tomb.buttons["tomb_qin_shihuang"].tap()
        let sources = tomb.buttons["资料与出处"]
        reach(sources, in: tomb, attempts: 14); sources.tap()
        let lastSource = tomb.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).allElementsBoundByIndex.last!
        reachReadingLink(lastSource, in: tomb); tomb.swipeUp()
        XCTAssertLessThanOrEqual(lastSource.frame.maxY, tomb.tabBars.firstMatch.frame.minY)
        shot("v48-qin-tomb-sources", tomb)
    }

    @MainActor func testV49HanCompleteHistoryPaths() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_han"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.staticTexts["这里列出实际即位的西汉与东汉皇帝。西汉前、后少帝保留称号并标明名讳争议；孺子婴未称帝，王莽所建新朝及新莽末年诸政权另见人物与事件。"].exists)
        XCTAssertTrue(sequence.buttons["succession_han_00"].exists)
        let formerShao = sequence.buttons["succession_han_02"]
        reachReadingLink(formerShao, in: sequence); XCTAssertTrue(formerShao.exists)
        let latterShao = sequence.buttons["succession_han_03"]
        reachReadingLink(latterShao, in: sequence); XCTAssertTrue(latterShao.exists)
        XCTAssertFalse(sequence.staticTexts["王莽"].exists)
        shot("v49-han-sequence-boundary", sequence)
        sequence.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.tabBars.buttons["帝序"].tap()
        person.buttons["succession_han_00"].tap()
        person.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(person.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: person)
        XCTAssertTrue(person.buttons["articleContents"].exists)
        shot("v49-han-gaozu-reader", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_texts"].tap()
        let slips = heritage.buttons["artifact_v49h_juyan_slips"]
        reachReadingLink(slips, in: heritage); slips.tap()
        XCTAssertTrue(heritage.staticTexts["边塞日常行政留下的木简"].waitForExistence(timeout: 5))
        shot("v49-han-juyan-slips", heritage)
        heritage.terminate()

        let tomb = XCUIApplication()
        tomb.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        tomb.launch()
        XCTAssertTrue(tomb.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        tomb.tabBars.buttons["遗珍"].tap()
        tomb.buttons["collectionCategory_tombs"].tap()
        let baling = tomb.buttons["tomb_han_wen"]
        reachReadingLink(baling, in: tomb); baling.tap()
        let sources = tomb.buttons["资料与出处"]
        reach(sources, in: tomb, attempts: 12); sources.tap()
        XCTAssertTrue(tomb.buttons["source_v49h_ncha_baling"].waitForExistence(timeout: 5))
        shot("v49-han-baling-source", tomb)
    }

    @MainActor func testV50SuiCompleteHistoryPaths() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_sui"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.buttons["succession_v50s_01"].exists)
        let yangTong = sequence.buttons["succession_v50s_05"]
        reachReadingLink(yangTong, in: sequence)
        XCTAssertTrue(yangTong.exists)
        shot("v50-sui-parallel-sequence", sequence)
        sequence.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.tabBars.buttons["帝序"].tap()
        person.buttons["succession_v50s_01"].tap()
        person.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(person.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: person)
        XCTAssertTrue(person.buttons["articleContents"].waitForExistence(timeout: 5))
        shot("v50-sui-wendi-reader", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_objects"].tap()
        let bottle = heritage.buttons["artifact_v50s_obj_flat"]
        reachReadingLink(bottle, in: heritage); bottle.tap()
        XCTAssertTrue(heritage.staticTexts["观看提示"].waitForExistence(timeout: 5))
        XCTAssertTrue(heritage.buttons["explore_sui_lijingxun"].exists)
        shot("v50-sui-lijingxun-object", heritage)
    }

    @MainActor func testV51ThreeKingdomsParallelHistoryPaths() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "three_kingdoms"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_three_kingdoms"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.descendants(matching: .any)["successionGroup_曹魏"].exists)
        XCTAssertTrue(sequence.buttons["succession_v51tk_wei01"].exists)
        let shu = sequence.descendants(matching: .any)["successionGroup_蜀汉"]
        reach(shu, in: sequence, attempts: 10)
        XCTAssertTrue(shu.exists)
        let wu = sequence.descendants(matching: .any)["successionGroup_孙吴"]
        reach(wu, in: sequence, attempts: 12)
        XCTAssertTrue(wu.exists)
        shot("v51-three-kingdoms-parallel-sequence", sequence)
        sequence.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "three_kingdoms"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.tabBars.buttons["帝序"].tap()
        person.buttons["succession_v51tk_wei01"].tap()
        person.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(person.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: person)
        XCTAssertTrue(person.buttons["articleContents"].waitForExistence(timeout: 5))
        shot("v51-caopi-reader", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "three_kingdoms"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_texts"].tap()
        let slips = heritage.buttons["artifact_v51tk_obj_wujian"]
        reachReadingLink(slips, in: heritage); slips.tap()
        XCTAssertTrue(heritage.staticTexts["十万余枚基层行政档案"].waitForExistence(timeout: 5))
        let sources = heritage.buttons["资料与出处"]
        reach(sources, in: heritage, attempts: 12); sources.tap()
        XCTAssertTrue(heritage.buttons["source_v51tk_wujian"].waitForExistence(timeout: 5))
        shot("v51-wujian-source", heritage)
    }

    @MainActor func testV52JinParallelHistoryPaths() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_jin"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.descendants(matching: .any)["successionGroup_西晋"].exists)
        XCTAssertTrue(sequence.buttons["succession_v52j_west01"].exists)
        let eastern = sequence.descendants(matching: .any)["successionGroup_东晋"]
        reach(eastern, in: sequence, attempts: 10)
        XCTAssertTrue(eastern.exists)
        shot("v52-jin-parallel-sequence", sequence)
        sequence.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.tabBars.buttons["帝序"].tap()
        person.buttons["succession_v52j_west01"].tap()
        person.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(person.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: person)
        XCTAssertTrue(person.buttons["articleContents"].waitForExistence(timeout: 5))
        shot("v52-jin-wudi-reader", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_texts"].tap()
        let slips = heritage.buttons["artifact_v52j_obj_wujian"]
        reachReadingLink(slips, in: heritage); slips.tap()
        XCTAssertTrue(heritage.staticTexts["纸面制度之外的基层记录"].waitForExistence(timeout: 5))
        shot("v52-jin-document", heritage)
    }

    @MainActor func testV53NorthernSouthernParallelHistoryPaths() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_northern_southern"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.descendants(matching: .any)["successionGroup_南朝宋"].exists)
        XCTAssertTrue(sequence.buttons["succession_v53ns_seq_1_01"].exists)
        let northernWei = sequence.descendants(matching: .any)["successionGroup_北魏"]
        reach(northernWei, in: sequence, attempts: 28)
        XCTAssertTrue(northernWei.exists)
        shot("v53-northern-southern-sequence", sequence)
        sequence.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.tabBars.buttons["帝序"].tap()
        person.buttons["succession_v53ns_seq_1_01"].tap()
        person.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(person.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: person)
        XCTAssertTrue(person.buttons["articleContents"].waitForExistence(timeout: 5))
        shot("v53-liuyu-reader", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_architecture"].tap()
        let caves = heritage.buttons["artifact_v53ns_obj_yungang"]
        reachReadingLink(caves, in: heritage); caves.tap()
        XCTAssertTrue(heritage.staticTexts["国家佛教与平城时代"].waitForExistence(timeout: 5))
        let sources = heritage.buttons["资料与出处"]
        reach(sources, in: heritage, attempts: 12); sources.tap()
        XCTAssertTrue(heritage.buttons["source_v53ns_yungang"].waitForExistence(timeout: 5))
        shot("v53-yungang-source", heritage)
    }

    @MainActor func testV54FiveDynastiesParallelHistoryPaths() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "five_dynasties"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_five_dynasties"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.descendants(matching: .any)["successionGroup_中原五代"].exists)
        XCTAssertTrue(sequence.buttons["succession_v54_seq_1_01"].exists)
        let southernTang = sequence.descendants(matching: .any)["successionGroup_南唐"]
        reach(southernTang, in: sequence, attempts: 26)
        XCTAssertTrue(southernTang.exists)
        shot("v54-five-dynasties-parallel-sequence", sequence)
        sequence.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "five_dynasties"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.tabBars.buttons["帝序"].tap()
        person.buttons["succession_v54_seq_1_01"].tap()
        person.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(person.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: person)
        XCTAssertTrue(person.buttons["articleContents"].waitForExistence(timeout: 5))
        shot("v54-zhuwen-reader", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "five_dynasties"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_objects"].tap()
        let painting = heritage.buttons["artifact_v54_obj_night"]
        reachReadingLink(painting, in: heritage); painting.tap()
        XCTAssertTrue(heritage.staticTexts["现存宋摹本，不能直接当作现场记录"].waitForExistence(timeout: 5))
        let sources = heritage.buttons["资料与出处"]
        reach(sources, in: heritage, attempts: 12); sources.tap()
        XCTAssertTrue(heritage.buttons["source_v54_night"].waitForExistence(timeout: 5))
        shot("v54-night-revels-source", heritage)
    }

    @MainActor func testV55SongLiaoXiaJinParallelHistoryPaths() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_song_liao_xia_jin"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.descendants(matching: .any)["successionGroup_北宋"].exists)
        let liao = sequence.descendants(matching: .any)["successionGroup_辽"]
        reach(liao, in: sequence, attempts: 34)
        XCTAssertTrue(liao.exists)
        XCTAssertTrue(sequence.buttons["succession_v55_seq_辽_01"].exists)
        shot("v55-song-liao-xia-jin-sequence", sequence)
        sequence.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.tabBars.buttons["帝序"].tap()
        let target = person.buttons["succession_v55_seq_辽_01"]
        reach(target, in: person, attempts: 34); target.tap()
        person.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(person.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: person)
        XCTAssertTrue(person.buttons["articleContents"].waitForExistence(timeout: 5))
        shot("v55-liao-taizu-reader", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_architecture"].tap()
        let mausoleums = heritage.buttons["artifact_v55_obj_xixialing"]
        reachReadingLink(mausoleums, in: heritage); mausoleums.tap()
        XCTAssertTrue(heritage.staticTexts["帝陵群归属与考古边界"].waitForExistence(timeout: 5))
        let sources = heritage.buttons["资料与出处"]
        reach(sources, in: heritage, attempts: 12); sources.tap()
        XCTAssertTrue(heritage.buttons["source_v55_xixialing"].waitForExistence(timeout: 5))
        shot("v55-western-xia-mausoleums-source", heritage)
    }

    @MainActor func testV56LiaoXiaJinPeopleAndRegencyCorrections() throws {
        let liao = XCUIApplication()
        liao.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        liao.launch()
        XCTAssertTrue(liao.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        liao.tabBars.buttons["帝序"].tap()
        let daozong = liao.buttons["succession_v55_seq_辽_08"]
        reach(daozong, in: liao, attempts: 38); daozong.tap()
        liao.buttons["personHero"].tap()
        liao.buttons["category_court"].tap()
        let guanyin = liao.buttons["court_s_liao_xiaoguanyin"]
        reach(guanyin, in: liao, attempts: 12)
        XCTAssertTrue(guanyin.exists)
        guanyin.tap()
        XCTAssertTrue(liao.staticTexts["辽道宗宣懿皇后与诗人"].waitForExistence(timeout: 5))
        openArticle(in: liao)
        XCTAssertTrue(liao.staticTexts["证据与边界"].waitForExistence(timeout: 5))
        shot("v56-xiao-guanyin-reader", liao)
        liao.terminate()

        let xia = XCUIApplication()
        xia.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        xia.launch()
        XCTAssertTrue(xia.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        xia.tabBars.buttons["帝序"].tap()
        let huizong = xia.buttons["succession_v55_seq_西夏_03"]
        reach(huizong, in: xia, attempts: 46); huizong.tap()
        xia.buttons["personHero"].tap()
        xia.buttons["category_court"].tap()
        let bigLiang = xia.buttons["court_s_xia_liangtaihou"]
        reach(bigLiang, in: xia, attempts: 12)
        XCTAssertTrue(bigLiang.exists)
        bigLiang.tap()
        XCTAssertTrue(xia.staticTexts["大梁太后"].waitForExistence(timeout: 5))
        XCTAssertTrue(xia.staticTexts["西夏惠宗朝摄政者"].exists)
        shot("v56-great-liang-regent", xia)
    }

    @MainActor func testV57ShangEvidenceBoundedLearningPath() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "shang"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_shang"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.buttons["succession_v57_shang_seq_01"].exists)
        XCTAssertTrue(sequence.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "个人在位年待考")).firstMatch.exists)
        shot("v57-shang-sequence", sequence)
        sequence.buttons["succession_v57_shang_seq_01"].tap()
        sequence.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(sequence.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: sequence)
        XCTAssertTrue(sequence.buttons["articleContents"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.staticTexts["史料边界"].exists)
        shot("v57-shang-tang-reader", sequence)
        sequence.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "shang"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_texts"].tap()
        let oracle = heritage.buttons["artifact_v57_obj_oracle"]
        reachReadingLink(oracle, in: heritage); oracle.tap()
        XCTAssertTrue(heritage.staticTexts["晚商王室占卜与记事材料群"].waitForExistence(timeout: 5))
        let sources = heritage.buttons["资料与出处"]
        reach(sources, in: heritage, attempts: 12); sources.tap()
        XCTAssertTrue(heritage.buttons["source_v57_oracle"].waitForExistence(timeout: 5))
        shot("v57-oracle-sources", heritage)
    }

    @MainActor func testV58ZhouKingsIdeasAndMaterialEvidence() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "zhou"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_zhou"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.descendants(matching: .any)["successionGroup_西周"].exists)
        XCTAssertTrue(sequence.buttons["succession_v58_zhou_seq_w_01"].exists)
        XCTAssertTrue(sequence.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "断代方案")).firstMatch.exists)
        let eastern = sequence.descendants(matching: .any)["successionGroup_东周"]
        reach(eastern, in: sequence, attempts: 18)
        XCTAssertTrue(eastern.exists)
        shot("v58-zhou-two-period-sequence", sequence)
        sequence.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "zhou"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.tabBars.buttons["帝序"].tap()
        person.buttons["succession_v58_zhou_seq_w_01"].tap()
        person.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(person.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: person)
        XCTAssertTrue(person.buttons["articleContents"].waitForExistence(timeout: 5))
        XCTAssertTrue(person.staticTexts["史料边界"].exists)
        shot("v58-zhou-wuwang-reader", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "zhou"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_objects"].tap()
        let hezun = heritage.buttons["artifact_v58_obj_hezun"]
        reachReadingLink(hezun, in: heritage); hezun.tap()
        XCTAssertTrue(heritage.staticTexts["成王时期“宅兹中国”铭文"].waitForExistence(timeout: 5))
        let sources = heritage.buttons["资料与出处"]
        reach(sources, in: heritage, attempts: 12); sources.tap()
        XCTAssertTrue(heritage.buttons["source_v58_nmc_zzzg"].waitForExistence(timeout: 5))
        shot("v58-hezun-sources", heritage)
    }

    @MainActor func testV59XiaReceivedKingsAndArchaeologyBoundaries() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "xia"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(sequence.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.descendants(matching: .any)["successionPage_xia"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.buttons["succession_v59_xia_seq_01"].exists)
        XCTAssertTrue(sequence.staticTexts["传统王名 · 无可核年号"].exists)
        XCTAssertTrue(sequence.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不能平均拆成个人王年")).firstMatch.exists)
        shot("v59-xia-received-sequence", sequence)
        sequence.buttons["succession_v59_xia_seq_01"].tap()
        sequence.buttons["personHero"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(sequence.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: sequence)
        XCTAssertTrue(sequence.buttons["articleContents"].waitForExistence(timeout: 5))
        XCTAssertTrue(sequence.staticTexts["阅读传世夏王"].exists)
        XCTAssertTrue(sequence.staticTexts["结论与证据边界"].exists)
        shot("v59-yu-evidence-reader", sequence)
        sequence.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "xia"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_objects"].tap()
        let bronze = heritage.buttons["artifact_v59_obj_bronze_jue"]
        reachReadingLink(bronze, in: heritage); bronze.tap()
        XCTAssertTrue(heritage.staticTexts["目前所知很早的青铜容器"].waitForExistence(timeout: 5))
        let sources = heritage.buttons["资料与出处"]
        reach(sources, in: heritage, attempts: 12); sources.tap()
        XCTAssertTrue(heritage.buttons["source_v59_nmc_jue"].waitForExistence(timeout: 5))
        shot("v59-bronze-jue-source", heritage)
    }

    @MainActor func testV60TangCourtPeopleAndMaterialHistory() throws {
        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(person.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        person.tabBars.buttons["帝序"].tap()
        let xuanzong = person.buttons["succession_t_9"]
        reach(xuanzong, in: person, attempts: 20); xuanzong.tap()
        person.buttons["personHero"].tap()
        person.buttons["category_court"].tap()
        let guifei = person.buttons["court_t_yang_guifei"]
        reach(guifei, in: person, attempts: 18)
        XCTAssertTrue(guifei.exists)
        guifei.tap()
        XCTAssertTrue(person.staticTexts["杨贵妃"].waitForExistence(timeout: 5))
        openArticle(in: person)
        XCTAssertTrue(person.buttons["articleContents"].waitForExistence(timeout: 5))
        XCTAssertTrue(person.staticTexts["资料边界与继续阅读"].exists)
        shot("v60-yang-guifei-reader", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_objects"].tap()
        let horse = heritage.buttons["artifact_v60_obj_horse"]
        reachReadingLink(horse, in: heritage); horse.tap()
        XCTAssertTrue(heritage.staticTexts["何家村窖藏与宫廷舞马"].waitForExistence(timeout: 5))
        let sources = heritage.buttons["资料与出处"]
        reach(sources, in: heritage, attempts: 12); sources.tap()
        XCTAssertTrue(heritage.buttons["source_v60_sxhm_horse"].waitForExistence(timeout: 5))
        shot("v60-dancing-horse-source", heritage)
    }

    @MainActor func testV61TangTombsAndGrassrootsEvidence() throws {
        let tombs = XCUIApplication()
        tombs.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        tombs.launch()
        XCTAssertTrue(tombs.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(tombs.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        tombs.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(tombs.buttons["collectionCategory_tombs"].waitForExistence(timeout: 5))
        tombs.buttons["collectionCategory_tombs"].tap()
        let zhaoling = tombs.buttons["v61_tomb_zhaoling"]
        reachReadingLink(zhaoling, in: tombs); zhaoling.tap()
        XCTAssertTrue(tombs.staticTexts["陵寝与历史"].waitForExistence(timeout: 5))
        XCTAssertTrue(tombs.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "主陵地宫未主动发掘")).firstMatch.exists)
        let sources = tombs.buttons["资料与出处"]
        reach(sources, in: tombs, attempts: 12); sources.tap()
        XCTAssertTrue(tombs.buttons["source_v61_shaanxi_tombs"].waitForExistence(timeout: 5))
        let lastTombSource = tombs.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).allElementsBoundByIndex.last!
        reachReadingLink(lastTombSource, in: tombs); tombs.swipeUp()
        XCTAssertLessThanOrEqual(lastTombSource.frame.maxY, tombs.tabBars.firstMatch.frame.minY)
        shot("v61-tang-zhaoling-source", tombs)
        tombs.terminate()

        let evidence = XCUIApplication()
        evidence.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        evidence.launch()
        XCTAssertTrue(evidence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        evidence.tabBars.buttons["遗珍"].tap()
        evidence.buttons["collectionCategory_texts"].tap()
        let seal = evidence.buttons["artifact_v61_obj_dunhuang_seal_calendar"]
        reachReadingLink(seal, in: evidence); seal.tap()
        XCTAssertTrue(evidence.staticTexts["县级用印与日常政务"].waitForExistence(timeout: 5))
        let evidenceSources = evidence.buttons["资料与出处"]
        reach(evidenceSources, in: evidence, attempts: 12); evidenceSources.tap()
        XCTAssertTrue(evidence.buttons["source_v61_nlc_dunhuang_admin"].waitForExistence(timeout: 5))
        let lastEvidenceSource = evidence.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).allElementsBoundByIndex.last!
        reachReadingLink(lastEvidenceSource, in: evidence); evidence.swipeUp()
        XCTAssertLessThanOrEqual(lastEvidenceSource.frame.maxY, evidence.tabBars.firstMatch.frame.minY)
        shot("v61-dunhuang-seal-calendar-source", evidence)
    }

    @MainActor func testV62SongImperialTombsAndEvidenceBoundaries() throws {
        let tombs = XCUIApplication()
        tombs.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        tombs.launch()
        XCTAssertTrue(tombs.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(tombs.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        tombs.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(tombs.buttons["collectionCategory_tombs"].waitForExistence(timeout: 5))
        tombs.buttons["collectionCategory_tombs"].tap()
        let yongzhao = tombs.buttons["v62_tomb_yongzhao"]
        reachReadingLink(yongzhao, in: tombs); yongzhao.tap()
        XCTAssertTrue(tombs.staticTexts["陵寝与历史"].waitForExistence(timeout: 5))
        XCTAssertTrue(tombs.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "现代复原构件")).firstMatch.exists)
        let sourceToggle = tombs.buttons["资料与出处"]
        reach(sourceToggle, in: tombs, attempts: 12); sourceToggle.tap()
        XCTAssertTrue(tombs.buttons["source_v62_gongyi_plan"].waitForExistence(timeout: 5))
        let lastTombSource = tombs.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).allElementsBoundByIndex.last!
        reachReadingLink(lastTombSource, in: tombs); tombs.swipeUp()
        XCTAssertLessThanOrEqual(lastTombSource.frame.maxY, tombs.tabBars.firstMatch.frame.minY)
        shot("v62-song-yongzhao-source", tombs)
        tombs.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_architecture"].tap()
        let sixTombs = heritage.buttons["artifact_v62_obj_shaoxing_group"]
        reachReadingLink(sixTombs, in: heritage); sixTombs.tap()
        XCTAssertTrue(heritage.staticTexts["攒宫与无法实现的北归"].waitForExistence(timeout: 5))
        XCTAssertTrue(heritage.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不表示现场只有六座墓")).firstMatch.exists)
        let heritageSources = heritage.buttons["资料与出处"]
        reach(heritageSources, in: heritage, attempts: 12); heritageSources.tap()
        XCTAssertTrue(heritage.buttons["source_v62_shaoxing_six"].waitForExistence(timeout: 5))
        let lastHeritageSource = heritage.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).allElementsBoundByIndex.last!
        reachReadingLink(lastHeritageSource, in: heritage); heritage.swipeUp()
        XCTAssertLessThanOrEqual(lastHeritageSource.frame.maxY, heritage.tabBars.firstMatch.frame.minY)
        shot("v62-song-six-tombs-source", heritage)
    }


    @MainActor func testV63LiaoXiaJinAndYuanBurialEvidence() throws {
        let frontier = XCUIApplication()
        frontier.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        frontier.launch()
        XCTAssertTrue(frontier.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(frontier.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        frontier.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(frontier.buttons["collectionCategory_tombs"].waitForExistence(timeout: 5))
        frontier.buttons["collectionCategory_tombs"].tap()
        let xixia = frontier.buttons["v63_tomb_xixia_no3"]
        reachReadingLink(xixia, in: frontier); xixia.tap()
        XCTAssertTrue(frontier.staticTexts["陵寝与历史"].waitForExistence(timeout: 5))
        XCTAssertTrue(frontier.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "传统推测")).firstMatch.exists)
        let sourceToggle = frontier.buttons["资料与出处"]
        reach(sourceToggle, in: frontier, attempts: 12); sourceToggle.tap()
        XCTAssertTrue(frontier.buttons["source_v63_xixia_neac"].waitForExistence(timeout: 5))
        let lastFrontierSource = frontier.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).allElementsBoundByIndex.last!
        reachReadingLink(lastFrontierSource, in: frontier); frontier.swipeUp()
        XCTAssertLessThanOrEqual(lastFrontierSource.frame.maxY, frontier.tabBars.firstMatch.frame.minY)
        shot("v63-xixia-numbered-tomb-source", frontier)
        frontier.terminate()

        let yuan = XCUIApplication()
        yuan.launchArguments = ["--uitesting", "--ui-dynasty", "yuan"]
        yuan.launch()
        XCTAssertTrue(yuan.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        yuan.tabBars.buttons["遗珍"].tap()
        XCTAssertFalse(yuan.buttons["collectionCategory_tombs"].exists)
        yuan.buttons["collectionCategory_objects"].tap()
        let secretBurial = yuan.buttons["artifact_v63_obj_yuan_secret"]
        reachReadingLink(secretBurial, in: yuan); secretBurial.tap()
        XCTAssertTrue(yuan.staticTexts["没有确定遗址，也是一项历史结论"].waitForExistence(timeout: 5))
        XCTAssertTrue(yuan.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不虚构忽必烈")).firstMatch.exists)
        let yuanSources = yuan.buttons["资料与出处"]
        reach(yuanSources, in: yuan, attempts: 12); yuanSources.tap()
        XCTAssertTrue(yuan.buttons["source_v63_yuan_research"].waitForExistence(timeout: 5))
        let lastYuanSource = yuan.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).allElementsBoundByIndex.last!
        reachReadingLink(lastYuanSource, in: yuan); yuan.swipeUp()
        XCTAssertLessThanOrEqual(lastYuanSource.frame.maxY, yuan.tabBars.firstMatch.frame.minY)
        shot("v63-yuan-secret-burial-source", yuan)
    }


    @MainActor func testV64MingQingMaterialHeritageCategories() throws {
        let ming = XCUIApplication()
        ming.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        ming.launch()
        XCTAssertTrue(ming.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(ming.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        ming.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(ming.buttons["collectionCategory_objects"].waitForExistence(timeout: 5))
        XCTAssertTrue(ming.buttons["collectionCategory_architecture"].exists)
        ming.buttons["collectionCategory_architecture"].tap()
        let forbiddenCity = ming.buttons["artifact_v64_obj_forbidden"]
        reachReadingLink(forbiddenCity, in: ming); forbiddenCity.tap()
        XCTAssertTrue(ming.staticTexts["明代营建与清代持续改造的权力空间"].waitForExistence(timeout: 5))
        XCTAssertTrue(ming.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "并非全部保持一四二〇年原状")).firstMatch.exists)
        let mingSources = ming.buttons["资料与出处"]
        reach(mingSources, in: ming, attempts: 12); mingSources.tap()
        XCTAssertTrue(ming.buttons["source_v64_forbidden"].waitForExistence(timeout: 5))
        let lastMingSource = ming.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).allElementsBoundByIndex.last!
        reachReadingLink(lastMingSource, in: ming); ming.swipeUp()
        XCTAssertLessThanOrEqual(lastMingSource.frame.maxY, ming.tabBars.firstMatch.frame.minY)
        shot("v64-ming-forbidden-city-source", ming)
        ming.terminate()

        let qing = XCUIApplication()
        qing.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        qing.launch()
        XCTAssertTrue(qing.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        qing.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(qing.buttons["collectionCategory_objects"].waitForExistence(timeout: 5))
        XCTAssertTrue(qing.buttons["collectionCategory_architecture"].exists)
        qing.buttons["collectionCategory_objects"].tap()
        let enamel = qing.buttons["artifact_v64_obj_enamel"]
        reachReadingLink(enamel, in: qing); enamel.tap()
        XCTAssertTrue(qing.staticTexts["外来材料知识与宫廷作坊试验"].waitForExistence(timeout: 5))
        XCTAssertTrue(qing.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不能把所有粉彩瓷")).firstMatch.exists)
        let qingSources = qing.buttons["资料与出处"]
        reach(qingSources, in: qing, attempts: 12); qingSources.tap()
        XCTAssertTrue(qing.buttons["source_v64_enamel"].waitForExistence(timeout: 5))
        let lastQingSource = qing.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_")).allElementsBoundByIndex.last!
        reachReadingLink(lastQingSource, in: qing); qing.swipeUp()
        XCTAssertLessThanOrEqual(lastQingSource.frame.maxY, qing.tabBars.firstMatch.frame.minY)
        shot("v64-qing-enamel-source", qing)
    }

    @MainActor func testV65MingQingEconomicAndSocialHistory() throws {
        let ming = XCUIApplication()
        ming.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        ming.launch()
        XCTAssertTrue(ming.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(ming.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        ming.tabBars.buttons["帝序"].tap()
        let wanli = ming.buttons["succession_13"]
        reach(wanli, in: ming, attempts: 20); wanli.tap()
        ming.buttons["personHero"].tap()
        ming.buttons["category_events"].tap()
        ming.buttons["eventCategory_社会"].tap()
        let urban = ming.buttons["event_v65m_urban"]
        reachReadingLink(urban, in: ming); urban.tap()
        XCTAssertTrue(ming.staticTexts["城市就业、消费与社会交往扩展"].waitForExistence(timeout: 5))
        XCTAssertTrue(ming.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "并非所有地区和家庭同步进入富裕生活")).firstMatch.exists)
        let mingSources = ming.buttons["资料与出处"]
        reach(mingSources, in: ming, attempts: 12); mingSources.tap()
        XCTAssertTrue(ming.buttons["source_v65_cssn_silver_social"].waitForExistence(timeout: 5))
        shot("v65-ming-urban-life-source", ming)
        ming.terminate()

        let qing = XCUIApplication()
        qing.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        qing.launch()
        XCTAssertTrue(qing.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        qing.tabBars.buttons["帝序"].tap()
        let xuantong = qing.buttons["succession_q_11"]
        reach(xuantong, in: qing, attempts: 20); xuantong.tap()
        qing.buttons["personHero"].tap()
        qing.buttons["category_events"].tap()
        qing.buttons["eventCategory_社会"].tap()
        let plague = qing.buttons["event_v65q_plague"]
        reachReadingLink(plague, in: qing); plague.tap()
        XCTAssertTrue(qing.staticTexts["东北肺鼠疫与近代防疫实践"].waitForExistence(timeout: 5))
        XCTAssertTrue(qing.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不能写成一人独自指挥整个东北")).firstMatch.exists)
        let wu = qing.buttons["explore_q_wuliande"]
        reachReadingLink(wu, in: qing); wu.tap()
        XCTAssertTrue(qing.staticTexts["伍连德"].waitForExistence(timeout: 5))
        openArticle(in: qing)
        XCTAssertTrue(qing.staticTexts["从医师到全权总医官"].waitForExistence(timeout: 5))
        XCTAssertTrue(qing.buttons["articleContents"].exists)
        shot("v65-wu-liande-reader", qing)
    }

    @MainActor func testV66WomenKnowledgeEducationAndJustice() throws {
        let ming = XCUIApplication()
        ming.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        ming.launch()
        XCTAssertTrue(ming.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        ming.tabBars.buttons["帝序"].tap()
        let zhengde = ming.buttons["succession_10"]
        reach(zhengde, in: ming, attempts: 18); zhengde.tap()
        ming.buttons["personHero"].tap()
        ming.buttons["eventCategory_文化"].tap()
        let cases = ming.buttons["event_v66m_tan_cases"]
        reachReadingLink(cases, in: ming); cases.tap()
        XCTAssertTrue(ming.staticTexts["《女医杂言》刊行并保存女性诊疗经验"].waitForExistence(timeout: 5))
        XCTAssertTrue(ming.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不能证明谈允贤曾任宫廷女医")).firstMatch.exists)
        let tan = ming.buttons["explore_m_tanyunxian"]
        reachReadingLink(tan, in: ming); tan.tap()
        XCTAssertTrue(ming.staticTexts["谈允贤"].waitForExistence(timeout: 5))
        openArticle(in: ming)
        XCTAssertTrue(ming.staticTexts["家传医学与女性求医处境"].waitForExistence(timeout: 5))
        XCTAssertTrue(ming.buttons["articleContents"].exists)
        shot("v66-tan-yunxian-reader", ming)
        ming.terminate()

        let qing = XCUIApplication()
        qing.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        qing.launch()
        XCTAssertTrue(qing.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        qing.tabBars.buttons["帝序"].tap()
        let guangxu = qing.buttons["succession_q_10"]
        reach(guangxu, in: qing, attempts: 20); guangxu.tap()
        qing.buttons["personHero"].tap()
        qing.buttons["eventCategory_文化"].tap()
        let allCulture = qing.buttons["category_events"]
        reach(allCulture, in: qing, attempts: 12); allCulture.tap()
        let newspaper = qing.buttons["event_v66q_womens_journal"]
        reachReadingLink(newspaper, in: qing); newspaper.tap()
        XCTAssertTrue(qing.staticTexts["秋瑾创办《中国女报》"].waitForExistence(timeout: 5))
        XCTAssertTrue(qing.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "只出版两期")).firstMatch.exists)
        let qiu = qing.buttons["explore_q_qiujin"]
        reachReadingLink(qiu, in: qing); qiu.tap()
        XCTAssertTrue(qing.staticTexts["秋瑾"].waitForExistence(timeout: 5))
        openArticle(in: qing)
        XCTAssertTrue(qing.staticTexts["《中国女报》向谁发言"].waitForExistence(timeout: 5))
        let sources = qing.buttons["资料与出处"]
        reach(sources, in: qing, attempts: 14); sources.tap()
        let lastSource = qing.buttons["source_v66_zs_women_school"]
        reachReadingLink(lastSource, in: qing); qing.swipeUp()
        XCTAssertTrue(lastSource.exists)
        XCTAssertLessThanOrEqual(lastSource.frame.maxY, qing.buttons["narrationToggle"].frame.minY)
        shot("v66-qiu-jin-sources", qing)
    }

    @MainActor func testV68YuanPeopleTradeAndEvidenceBoundaries() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "yuan"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(app.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        app.tabBars.buttons["帝序"].tap()
        let kublai = app.buttons["succession_y_0"]
        reach(kublai, in: app, attempts: 20); kublai.tap()
        app.buttons["personHero"].tap()
        app.buttons["eventCategory_经济"].tap()
        let finance = app.buttons["event_v50y_ahema_finance"]
        reachReadingLink(finance, in: app); finance.tap()
        XCTAssertTrue(app.staticTexts["阿合马主持财赋与专卖"].waitForExistence(timeout: 5))
        let ahmad = app.buttons["explore_y_ahmad_fanakati"]
        reachReadingLink(ahmad, in: app); ahmad.tap()
        XCTAssertTrue(app.staticTexts["阿合马"].waitForExistence(timeout: 5))
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["为什么需要新的财源"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["articleContents"].exists)
        shot("v68-yuan-ahmad-reader", app)
        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.tabBars.buttons["遗珍"].tap()
        app.buttons["collectionCategory_texts"].tap()
        let letter = app.buttons["artifact_v50y_obj_autumn_letter"]
        reachReadingLink(letter, in: app); letter.tap()
        XCTAssertTrue(app.staticTexts["元 · 家书署名与代书痕迹"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "正文实为赵孟頫代书")).firstMatch.exists)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app, attempts: 14); sources.tap()
        let source = app.buttons["source_v50y_guan_letter"]
        reachReadingLink(source, in: app); app.swipeUp()
        XCTAssertLessThanOrEqual(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v68-autumn-letter-sources", app)
    }

    @MainActor func testV69LateTangAndSongReignDepth() throws {
        let tang = XCUIApplication()
        tang.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        tang.launch()
        XCTAssertTrue(tang.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertEqual(tang.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        tang.tabBars.buttons["帝序"].tap()
        let yizong = tang.buttons["succession_t_20"]
        reach(yizong, in: tang, attempts: 28); yizong.tap()
        tang.buttons["personHero"].tap()
        tang.buttons["eventCategory_军事"].tap()
        let annam = tang.buttons["event_v51t_annam_recovery"]
        reachReadingLink(annam, in: tang); annam.tap()
        XCTAssertTrue(tang.staticTexts["安南失守与高骈收复交州"].waitForExistence(timeout: 5))
        let gaopian = tang.buttons["explore_t_gaopian"]
        reachReadingLink(gaopian, in: tang); gaopian.tap()
        XCTAssertTrue(tang.staticTexts["高骈"].waitForExistence(timeout: 5))
        openArticle(in: tang)
        XCTAssertTrue(tang.staticTexts["安南收复依赖运输与协同"].waitForExistence(timeout: 5))
        shot("v69-gao-pian-reader", tang)
        tang.terminate()

        let song = XCUIApplication()
        song.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        song.launch()
        XCTAssertTrue(song.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        song.tabBars.buttons["帝序"].tap()
        let zhezong = song.buttons["succession_s_6"]
        reach(zhezong, in: song, attempts: 22); zhezong.tap()
        song.buttons["personHero"].tap()
        song.buttons["eventCategory_军事"].tap()
        let pingxia = song.buttons["event_v51s_pingxia"]
        reachReadingLink(pingxia, in: song); pingxia.tap()
        XCTAssertTrue(song.staticTexts["章楶筑平夏城并组织防御"].waitForExistence(timeout: 5))
        let zhangjie = song.buttons["explore_s_zhangjie"]
        reachReadingLink(zhangjie, in: song); zhangjie.tap()
        let articleEntry = song.buttons["articleEntry"]
        reach(articleEntry, in: song); articleEntry.tap()
        if !song.buttons["articleContents"].waitForExistence(timeout: 5) {
            song.activate()
            reach(articleEntry, in: song); articleEntry.tap()
        }
        XCTAssertTrue(song.buttons["articleContents"].waitForExistence(timeout: 5))
        XCTAssertTrue(song.staticTexts["平夏城是一套工程方案"].waitForExistence(timeout: 5))
        shot("v69-zhang-jie-reader", song)
    }

    @MainActor func testV70GlobalSearchCrossesContentTypes() throws {
        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        for tab in ["朝代", "帝序", "家族", "遗珍"] {
            heritage.tabBars.buttons[tab].tap()
            XCTAssertTrue(heritage.buttons["globalSearch"].waitForExistence(timeout: 5))
        }
        heritage.buttons["globalSearch"].tap()
        XCTAssertTrue(heritage.descendants(matching: .any)["searchIntroduction"].waitForExistence(timeout: 5))
        let search = heritage.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("营造法式")
        let event = heritage.buttons["search_event_v47s_yingzao"]
        XCTAssertTrue(event.waitForExistence(timeout: 5))
        let keyboard = heritage.keyboards.firstMatch
        XCTAssertTrue(keyboard.exists)
        let resultsStart = event.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5))
        let resultsEnd = resultsStart.withOffset(CGVector(dx: 0, dy: -180))
        resultsStart.press(forDuration: 0.05, thenDragTo: resultsEnd)
        XCTAssertTrue(keyboard.waitForNonExistence(timeout: 5))
        let object = heritage.buttons["search_object_v47s_yingzao_book"]
        reach(object, in: heritage, attempts: 10)
        shot("v70-global-search-mixed-results", heritage)
        object.tap()
        XCTAssertTrue(heritage.staticTexts["《营造法式》"].waitForExistence(timeout: 5))
        heritage.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.buttons["globalSearch"].tap()
        let personSearch = person.searchFields.firstMatch
        XCTAssertTrue(personSearch.waitForExistence(timeout: 5)); personSearch.tap(); personSearch.typeText("高骈")
        let gaopian = person.buttons["search_person_t_gaopian"]
        XCTAssertTrue(gaopian.waitForExistence(timeout: 5))
        shot("v70-global-search-person", person)
        gaopian.tap()
        XCTAssertTrue(person.staticTexts["高骈"].waitForExistence(timeout: 5))
        XCTAssertTrue(person.staticTexts["晚唐将领"].exists)
    }

    @MainActor func testV71HanReignLinksAndLiangDowager() throws {
        let searchApp = XCUIApplication()
        searchApp.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        searchApp.launch()
        XCTAssertTrue(searchApp.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        searchApp.buttons["globalSearch"].tap()
        let search = searchApp.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("梁妠")
        let liang = searchApp.buttons["search_person_han_liangna"]
        XCTAssertTrue(liang.waitForExistence(timeout: 5)); liang.tap()
        XCTAssertTrue(searchApp.staticTexts["顺烈皇后、皇太后"].waitForExistence(timeout: 5))
        XCTAssertTrue(searchApp.buttons["articleEntry"].exists)
        searchApp.buttons["category_events"].tap()
        XCTAssertTrue(searchApp.buttons["event_v52h_liang_dowager_regency"].waitForExistence(timeout: 5))
        shot("v71-liang-dowager-events", searchApp)
        searchApp.terminate()

        let reign = XCUIApplication()
        reign.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        reign.launch()
        XCTAssertTrue(reign.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reign.tabBars.buttons["帝序"].tap()
        let chong = reign.buttons["succession_han_20"]
        reachReadingLink(chong, in: reign); chong.tap()
        reign.buttons["personHero"].tap()
        reign.buttons["category_court"].tap()
        XCTAssertTrue(reign.buttons["court_han_liangna"].waitForExistence(timeout: 5))
        XCTAssertTrue(reign.buttons["court_han_liangji"].exists)
        XCTAssertFalse(reign.buttons["court_han_zhangheng"].exists)
        shot("v71-chong-court-corrected", reign)
    }

    @MainActor func testV72SourceProvenanceLabels() throws {
        let event = XCUIApplication()
        event.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        event.launch()
        XCTAssertTrue(event.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        event.buttons["globalSearch"].tap()
        let search = event.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("蔡伦奏上改进造纸")
        let result = event.buttons["search_event_v49h_paper"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        let sources = event.buttons["资料与出处"]
        reach(sources, in: event, attempts: 16); sources.tap()
        XCTAssertFalse(event.staticTexts["sourceProvenanceNote"].exists)
        let transcript = event.staticTexts["sourceKind_v49h_houhanshu"]
        XCTAssertTrue(transcript.waitForExistence(timeout: 5))
        let scholarship = event.staticTexts["sourceKind_v49h_cambridge"]
        XCTAssertEqual(transcript.label, "古籍转录　zh.wikisource.org")
        XCTAssertEqual(scholarship.label, "学术研究　cambridge.org")
        reach(scholarship, in: event, attempts: 6)
        shot("v72-source-types-text-and-scholarship", event)
        event.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.tabBars.buttons["遗珍"].tap()
        heritage.buttons["collectionCategory_tombs"].tap()
        let baling = heritage.buttons["tomb_han_wen"]
        reachReadingLink(baling, in: heritage); baling.tap()
        let tombSources = heritage.buttons["资料与出处"]
        reach(tombSources, in: heritage, attempts: 14); tombSources.tap()
        let archaeology = heritage.staticTexts["sourceKind_v49h_ncha_baling"]
        XCTAssertTrue(archaeology.waitForExistence(timeout: 5))
        XCTAssertEqual(archaeology.label, "考古与遗产　ncha.gov.cn")
        reach(archaeology, in: heritage, attempts: 6)
        shot("v72-source-type-heritage", heritage)
    }

    @MainActor func testV73PortraitsUseVerifiedBookPages() throws {
        for (sequence, title, pageText) in [
            ("6", "《明史通俗演义》第20页绣像", "原书页题名依次为于谦、明英宗、明景帝"),
            ("16", "《明史通俗演义》第32页绣像", "原书页题名依次为熊廷弼、明怀宗、周皇后")
        ] {
            let app = launch()
            openEmperor(sequence, in: app)
            app.buttons["personHero"].tap()
            app.buttons["portraitEntry"].tap()
            XCTAssertTrue(app.staticTexts[title].waitForExistence(timeout: 5))
            shot("v73-book-page-image-" + sequence, app)
            XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label BEGINSWITH %@", pageText)).firstMatch.exists)
            let sources = app.buttons["资料与出处"]
            reach(sources, in: app, attempts: 12); sources.tap()
            XCTAssertFalse(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "bilibili.com")).firstMatch.exists)
            shot("v73-book-page-source-" + sequence, app)
            app.terminate()
        }
    }

    @MainActor func testV74TerritoryMapLegendAvoidsDecorativeDots() throws {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 20); dynasty.tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_song_liao_xia_jin"].waitForExistence(timeout: 5))
        let map = app.descendants(matching: .any)["territoryMap_song_liao_xia_jin"]
        reach(map, in: app, attempts: 12)
        for region in ["jin_state", "southern_song", "western_xia"] {
            XCTAssertTrue(app.descendants(matching: .any)["mapLegend_song_liao_xia_jin_" + region].exists)
        }
        shot("v74-territory-map-text-legend", app)
    }

    @MainActor func testV75RelationshipEvidenceReadsAsChinese() throws {
        let app = launch()
        app.buttons["personHero"].tap()
        app.buttons["category_records"].tap()
        let evidence = app.buttons["亲属关系的依据"]
        reach(evidence, in: app, attempts: 10); evidence.tap()
        let father = app.staticTexts["relationEvidence_yuanzhang_father_shizhen"]
        XCTAssertTrue(father.waitForExistence(timeout: 5))
        XCTAssertEqual(father.label, "朱元璋的父亲是朱世珍")
        XCTAssertFalse(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "→")).firstMatch.exists)
        shot("v75-relationship-evidence-sentence", app)
    }

    @MainActor func testV76SearchExplainsTruncatedResults() throws {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("皇帝")
        let summary = app.staticTexts["searchResultCount"]
        XCTAssertTrue(summary.waitForExistence(timeout: 5))
        XCTAssertTrue(summary.label.contains("显示相关度较高的前"))
        let peopleCount = app.staticTexts["searchSectionCount_people"]
        XCTAssertTrue(peopleCount.exists)
        XCTAssertTrue(peopleCount.label.contains("/"))
        XCTAssertFalse(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", " · ")).firstMatch.exists)
        shot("v76-search-total-and-visible-counts", app)
    }

    @MainActor func testV77ZhouTopicsExplainSourceTypes() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_zhou"], in: app, attempts: 8); app.buttons["dynasty_zhou"].tap()
        reach(app.buttons["zhouGuideEntry"], in: app, attempts: 12); app.buttons["zhouGuideEntry"].tap()
        app.buttons["zhouPeriod_春秋"].tap()
        reach(app.buttons["zhouTopic_confucius"], in: app, attempts: 10); app.buttons["zhouTopic_confucius"].tap()
        let note = app.staticTexts["zhouSourceProvenanceNote"]
        reach(note, in: app, attempts: 18)
        XCTAssertTrue(note.isHittable)
        XCTAssertEqual(app.staticTexts["zhouSourceKind_0"].label, "学术研究　cssn.cn")
        XCTAssertEqual(app.staticTexts["zhouSourceKind_1"].label, "公共机构　ve.china-embassy.gov.cn")
        XCTAssertEqual(app.staticTexts["zhouSourceKind_2"].label, "古籍转录　ctext.org")
        shot("v77-zhou-source-provenance", app)
    }

    @MainActor func testV78LongPagesClearTheTabBar() throws {
        let records = launch()
        records.buttons["personHero"].tap()
        records.buttons["category_records"].tap()
        let sources = records.buttons["资料与出处"]
        reach(sources, in: records, attempts: 18)
        XCTAssertLessThan(sources.frame.maxY, records.tabBars.firstMatch.frame.minY - 8)
        shot("v78-records-bottom-clearance", records)
        records.terminate()

        let portrait = launch()
        portrait.buttons["personHero"].tap()
        portrait.buttons["portraitEntry"].tap()
        let finalNote = portrait.staticTexts["历史画像未必是生前写生；作品资料及图像说明见原始出处。"]
        reach(finalNote, in: portrait, attempts: 20)
        XCTAssertLessThan(finalNote.frame.maxY, portrait.tabBars.firstMatch.frame.minY - 8)
        shot("v78-portrait-bottom-clearance", portrait)
    }

    @MainActor func testV79DynastyListEndsWithoutExcessBlankSpace() throws {
        let app = launch(enterFamily: false)
        let qing = app.buttons["dynasty_qing"]
        reach(qing, in: app, attempts: 20)
        app.swipeUp()
        let gap = app.tabBars.firstMatch.frame.minY - qing.frame.maxY
        XCTAssertGreaterThan(gap, 20)
        XCTAssertLessThan(gap, 60)
        shot("v79-dynasty-list-compact-ending", app)
    }

    @MainActor func testV80PageFamiliesUseCompactBottomSpacing() throws {
        let overview = launch(enterFamily: false)
        reach(overview.buttons["dynasty_sui"], in: overview, attempts: 10); overview.buttons["dynasty_sui"].tap()
        assertCompactPageEnding(overview.buttons["dynastyInterpretation_sui"], in: overview)
        shot("v80-dynasty-detail-compact-ending", overview)
        overview.terminate()

        let sequence = launch(enterFamily: false)
        sequence.tabBars.buttons["帝序"].tap()
        assertCompactPageEnding(sequence.staticTexts["successionEndNote"], in: sequence, attempts: 24)
        shot("v80-sequence-compact-ending", sequence)
        sequence.terminate()

        let person = launch()
        person.buttons["personHero"].tap(); person.buttons["category_records"].tap()
        assertCompactPageEnding(person.buttons["资料与出处"], in: person)
        shot("v80-person-records-compact-ending", person)
    }

    @MainActor func testV86MingQingCentralReadingsHaveFiveLayerDepth() throws {
        for (dynasty, query, personID, chapters) in [
            ("ming", "王守仁", "m40_wangshouren", ["从科举官员到龙场贬谪", "知行合一不是成功学口号", "南赣治理中的组织与强制", "宁王之乱与军功风波", "晚年军务与学说的多重遗产"]),
            ("qing", "林则徐", "q_linzexu", ["地方治理形成的行政经验", "朝廷争论与钦差权力的边界", "虎门销烟与文献能够确认的事实", "战争失败、革职与新疆经历", "译报、世界知识与后来的记忆"])
        ] {
            let app = XCUIApplication()
            app.launchArguments = ["--uitesting", "--ui-dynasty", dynasty]
            app.launch()
            XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
            app.buttons["globalSearch"].tap()
            let search = app.searchFields.firstMatch
            XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText(query)
            let result = app.buttons["search_person_" + personID]
            XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
            XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
            XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
            for chapter in chapters { XCTAssertTrue(app.buttons[chapter].exists) }
            XCTAssertTrue(app.buttons[chapters[2]].exists); app.buttons[chapters[2]].tap()
            XCTAssertTrue(app.staticTexts[chapters[2]].waitForExistence(timeout: 5))
            XCTAssertTrue(app.buttons["narrationToggle"].exists)
            if dynasty == "ming" {
                let toggle = app.buttons["narrationToggle"]
                toggle.tap()
                expectation(for: NSPredicate(format: "label == %@", "暂停朗读"), evaluatedWith: toggle)
                waitForExpectations(timeout: 30)
                XCTAssertTrue(app.sliders["narrationProgress"].waitForExistence(timeout: 5))
            }
            shot("v86-" + dynasty + "-layered-reading", app)
            app.terminate()
        }
    }

    @MainActor func testV87ContestedMingQingFiguresKeepEvidenceBoundaries() throws {
        for (dynasty, query, personID, chapters, target) in [
            ("ming", "袁崇焕", "m40_yuanchonghuan", ["文官进入辽东战场", "宁远胜利来自多年组织", "督师权限与毛文龙之死", "己巳之变与北京城下", "处刑、反间说与证据边界"], 4),
            ("qing", "梁启超", "q_liangqichao", ["从科举士人到维新作者", "《时务报》成为政治课堂", "戊戌失败后的海外转向", "《新民说》讨论公共能力", "思想变化不是简单反复"], 2)
        ] {
            let app = XCUIApplication()
            app.launchArguments = ["--uitesting", "--ui-dynasty", dynasty]
            app.launch()
            XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
            app.buttons["globalSearch"].tap()
            let search = app.searchFields.firstMatch
            XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText(query)
            let result = app.buttons["search_person_" + personID]
            XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
            XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
            XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
            for chapter in chapters { XCTAssertTrue(app.buttons[chapter].exists) }
            app.buttons[chapters[target]].tap()
            XCTAssertTrue(app.staticTexts[chapters[target]].waitForExistence(timeout: 5))
            if dynasty == "ming" {
                let toggle = app.buttons["narrationToggle"]
                toggle.tap()
                expectation(for: NSPredicate(format: "label == %@", "暂停朗读"), evaluatedWith: toggle)
                waitForExpectations(timeout: 30)
                XCTAssertTrue(app.sliders["narrationProgress"].waitForExistence(timeout: 5))
            }
            shot("v87-" + dynasty + "-evidence-bounded-reading", app)
            app.terminate()
        }
    }

    @MainActor func testV88InstitutionalReadingsKeepFiveLayerDepth() throws {
        for (dynasty, query, personID, chapters, target) in [
            ("ming", "魏忠贤", "m40_weizhongxian", ["从内廷差役到皇帝近侍", "外廷冲突怎样进入内廷", "杨涟弹劾与奏疏失去安全", "诏狱、追赃与政治暴力", "崇祯清算及其有限修复"], 3),
            ("qing", "洪秀全", "q_hongxiuquan", ["科举挫折与宗教解释", "金田起义与军事共同体", "定都天京与制度试验", "性别规范与权力等级的张力", "内部分裂、天京陷落与记忆"], 2)
        ] {
            let app = XCUIApplication()
            app.launchArguments = ["--uitesting", "--ui-dynasty", dynasty]
            app.launch()
            XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
            app.buttons["globalSearch"].tap()
            let search = app.searchFields.firstMatch
            XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText(query)
            let result = app.buttons["search_person_" + personID]
            XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
            XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
            XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
            for chapter in chapters { XCTAssertTrue(app.buttons[chapter].exists) }
            app.buttons[chapters[target]].tap()
            XCTAssertTrue(app.staticTexts[chapters[target]].waitForExistence(timeout: 5))
            if dynasty == "ming" {
                let toggle = app.buttons["narrationToggle"]
                XCTAssertTrue(toggle.exists); toggle.tap()
                expectation(for: NSPredicate(format: "label == %@", "暂停朗读"), evaluatedWith: toggle)
                waitForExpectations(timeout: 30)
                XCTAssertTrue(app.sliders["narrationProgress"].waitForExistence(timeout: 5))
            }
            shot("v88-" + dynasty + "-institutional-reading", app)
            app.terminate()
        }
    }

    @MainActor func testV89BeijingManIsProminentAndPrehistoryReadingsAreLayered() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_prehistory"].waitForExistence(timeout: 5)); app.buttons["dynasty_prehistory"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["prehistoryPage"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["在时间中观察遗址"].exists)
        shot("v89-prehistory-overview", app)
        let beijing = app.buttons["prehistoricGuide_zhoukoudian"]
        reach(beijing, in: app, attempts: 16); XCTAssertTrue(beijing.isHittable); beijing.tap()
        XCTAssertTrue(app.descendants(matching: .any)["prehistorySiteDetail_zhoukoudian"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["北京人遗址（周口店第一地点）"].exists)
        for title in ["从龙骨山到第一颗头盖骨", "洞穴里保存了哪些证据", "石器、取食与火的讨论", "年代从五十万年推到更早", "失踪化石与仍在继续的研究", "证据如何解读"] {
            XCTAssertTrue(app.staticTexts[title].exists)
        }
        reach(app.buttons["资料与出处"], in: app, attempts: 20)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v89-beijing-man-layered-reading", app)
        app.terminate()

        let searchApp = launch(enterFamily: false)
        searchApp.buttons["globalSearch"].tap()
        let search = searchApp.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("北京人")
        XCTAssertTrue(searchApp.buttons["search_site_zhoukoudian"].waitForExistence(timeout: 5))
        shot("v89-beijing-man-search", searchApp)
    }

    @MainActor func testV112PrehistoryMacroReadingIsDiscoverable() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_prehistory"].waitForExistence(timeout: 5))
        app.buttons["dynasty_prehistory"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["prehistoryPage"].waitForExistence(timeout: 5))

        let entry = app.buttons["prehistoryInterpretationEntry"]
        reach(entry, in: app, attempts: 12)
        XCTAssertTrue(entry.isHittable)
        shot("v112-prehistory-macro-entry", app)
        entry.tap()

        XCTAssertTrue(app.descendants(matching: .any)["prehistoryInterpretationPage"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["理解史前中国"].exists)
        XCTAssertTrue(app.staticTexts["百万年人类活动"].exists)
        shot("v112-prehistory-macro-reading-opening", app)

        let method = app.staticTexts["怎样阅读考古结论"]
        reach(method, in: app, attempts: 18)
        XCTAssertTrue(method.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v112-prehistory-macro-reading-ending", app)
    }

    @MainActor func testV113XiaAndShangInterpretationsAreLayered() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_xia"].waitForExistence(timeout: 5))
        app.buttons["dynasty_xia"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_xia"].waitForExistence(timeout: 5))
        let xiaEntry = app.buttons["dynastyInterpretation_xia"]
        reach(xiaEntry, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(xiaEntry.isHittable)
        shot("v113-xia-interpretation-entry", app)
        xiaEntry.tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_xia"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["三层证据不能混写"].exists)
        let xiaEnding = app.staticTexts["不让传说替代人物史"]
        reach(xiaEnding, in: app, attempts: 14)
        XCTAssertTrue(xiaEnding.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 8)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v113-xia-interpretation-ending", app)

        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertTrue(app.buttons["dynasty_shang"].waitForExistence(timeout: 5))
        app.buttons["dynasty_shang"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_shang"].waitForExistence(timeout: 5))
        let shangEntry = app.buttons["dynastyInterpretation_shang"]
        reach(shangEntry, in: app, attempts: 14)
        XCTAssertTrue(shangEntry.isHittable)
        shangEntry.tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_shang"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["两种尺度的证据"].exists)
        let writing = app.staticTexts["甲骨文记录了谁的世界"]
        reach(writing, in: app, attempts: 14)
        XCTAssertTrue(writing.exists)
        shot("v113-shang-writing-perspective", app)
    }

    @MainActor func testV114ZhouInterpretationAndTopicsRemainDistinct() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_zhou"].waitForExistence(timeout: 5))
        app.buttons["dynasty_zhou"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_zhou"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_zhou"]
        reach(interpretation, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        XCTAssertTrue(app.buttons["zhouGuideEntry"].exists)
        shot("v114-zhou-two-reading-layers", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_zhou"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["王年与证据边界"].exists)
        let society = app.staticTexts["礼器之外的人群"]
        reach(society, in: app, attempts: 16)
        XCTAssertTrue(society.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v114-zhou-interpretation-ending", app)
    }

    @MainActor func testV115QinInterpretationConnectsArchiveLawAndCollapse() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_qin"].waitForExistence(timeout: 5))
        app.buttons["dynasty_qin"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_qin"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_qin"]
        reach(interpretation, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        shot("v115-qin-interpretation-entry", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_qin"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["帝国从战国国家生长出来"].exists)
        let collapse = app.staticTexts["高效网络为何迅速崩解"]
        reach(collapse, in: app, attempts: 18)
        XCTAssertTrue(collapse.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v115-qin-interpretation-ending", app)
    }

    @MainActor func testV116HanInterpretationConnectsCourtFrontierAndSociety() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_han"].waitForExistence(timeout: 5))
        app.buttons["dynasty_han"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_han"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_han"]
        reach(interpretation, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        shot("v116-han-interpretation-entry", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_han"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["汉承秦制，不等于照抄秦朝"].exists)
        let interruption = app.staticTexts["新莽中断与东汉崩解不能只怪宫廷"]
        reach(interruption, in: app, attempts: 18)
        XCTAssertTrue(interruption.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v116-han-interpretation-ending", app)
    }

    @MainActor func testV117ThreeKingdomsInterpretationMovesBeyondBattles() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_three_kingdoms"].waitForExistence(timeout: 5))
        app.buttons["dynasty_three_kingdoms"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_three_kingdoms"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_three_kingdoms"]
        reach(interpretation, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        shot("v117-three-kingdoms-interpretation-entry", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_three_kingdoms"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["三国形成是一段过程，不是一个日期"].exists)
        let transition = app.staticTexts["归晋结束帝号并立，没有抹平区域差异"]
        reach(transition, in: app, attempts: 18)
        XCTAssertTrue(transition.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v117-three-kingdoms-interpretation-ending", app)
    }

    @MainActor func testV118JinInterpretationConnectsMigrationAndParallelRegimes() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_jin"].waitForExistence(timeout: 5))
        app.buttons["dynasty_jin"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_jin"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_jin"]
        reach(interpretation, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        shot("v118-jin-interpretation-entry", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_jin"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["西晋统一为何没有形成稳定交接"].exists)
        let life = app.staticTexts["清谈与书法之外，还有城市、生产和信仰"]
        reach(life, in: app, attempts: 18)
        XCTAssertTrue(life.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v118-jin-interpretation-ending", app)
    }

    @MainActor func testV119NorthernSouthernInterpretationConnectsStatesSocietyAndReunification() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_northern_southern"].waitForExistence(timeout: 5))
        reach(app.buttons["dynasty_northern_southern"], in: app, attempts: 12)
        app.buttons["dynasty_northern_southern"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_northern_southern"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_northern_southern"]
        reach(interpretation, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        shot("v119-northern-southern-interpretation-entry", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_northern_southern"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["九条帝序不是两条整齐平行线"].exists)
        let reunification = app.staticTexts["六世纪竞争如何走向新的统一"]
        reach(reunification, in: app, attempts: 20)
        XCTAssertTrue(reunification.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v119-northern-southern-interpretation-ending", app)
    }

    @MainActor func testV120SuiInterpretationConnectsReunificationLogisticsAndCollapse() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_sui"].waitForExistence(timeout: 5))
        reach(app.buttons["dynasty_sui"], in: app, attempts: 12)
        app.buttons["dynasty_sui"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_sui"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_sui"]
        reach(interpretation, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        shot("v120-sui-interpretation-entry", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_sui"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["从北周禅代到灭陈，统一分成许多步骤"].exists)
        app.buttons["dynastyContents"].tap()
        let collapseChapter = app.buttons["dynastyChapter_sui-collapse"]
        XCTAssertTrue(collapseChapter.waitForExistence(timeout: 5))
        collapseChapter.tap()
        let collapse = app.staticTexts["隋末不是一场起义或一次禅让"]
        XCTAssertTrue(collapse.isHittable)
        XCTAssertLessThan(collapse.frame.minY, app.tabBars.firstMatch.frame.minY)
        reach(app.buttons["资料与出处"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v120-sui-interpretation-ending", app)
    }

    @MainActor func testV121TangInterpretationConnectsWuZhouMobilityAndTransformation() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_tang"].waitForExistence(timeout: 5))
        reach(app.buttons["dynasty_tang"], in: app, attempts: 12)
        app.buttons["dynasty_tang"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_tang"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        shot("v121-tang-interpretation-entry", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_tang"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["建国、统一和贞观秩序不是同一时刻"].exists)
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.isHittable)
        contents.tap()
        let transformation = app.buttons["dynastyChapter_tang-transformation"]
        XCTAssertTrue(transformation.waitForExistence(timeout: 5))
        transformation.tap()
        let transformationHeading = app.staticTexts["安史以后是结构转型，不是一百五十年连续衰败"]
        XCTAssertTrue(transformationHeading.isHittable)
        XCTAssertLessThan(transformationHeading.frame.minY, app.tabBars.firstMatch.frame.minY)

        contents.tap()
        let lateTangChapter = app.buttons["dynastyChapter_tang-dazhong-xiantong"]
        XCTAssertTrue(lateTangChapter.waitForExistence(timeout: 5))
        shot("v297-tang-overview-contents", app)
        lateTangChapter.tap()
        let lateTang = app.staticTexts["从大中到咸通，晚唐的地方压力怎样显现"]
        XCTAssertTrue(lateTang.isHittable)
        XCTAssertLessThan(lateTang.frame.minY, app.tabBars.firstMatch.frame.minY)
        shot("v297-tang-overview-transition", app)
        contents.tap()
        let networksChapter = app.buttons["dynastyChapter_tang-xiantong-networks"]
        XCTAssertTrue(networksChapter.waitForExistence(timeout: 5))
        networksChapter.tap()
        let networks = app.staticTexts["咸通初年，河西守城与岭南转运"]
        XCTAssertTrue(networks.isHittable)
        XCTAssertLessThan(networks.frame.minY, app.tabBars.firstMatch.frame.minY)
        shot("v298-tang-overview-networks", app)
        contents.tap()
        let sourcesJump = app.buttons["dynastyContentsSources"]
        XCTAssertTrue(sourcesJump.waitForExistence(timeout: 5))
        sourcesJump.tap()
        let sources = app.buttons["资料与出处"]
        XCTAssertTrue(sources.waitForExistence(timeout: 5))
        XCTAssertTrue(sources.isHittable)
        XCTAssertLessThan(sources.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v121-tang-interpretation-ending", app)
    }

    @MainActor func testV122FiveDynastiesInterpretationShowsParallelStatesAndStagedIntegration() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_five_dynasties"].waitForExistence(timeout: 5))
        reach(app.buttons["dynasty_five_dynasties"], in: app, attempts: 14)
        app.buttons["dynasty_five_dynasties"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_five_dynasties"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        shot("v122-five-dynasties-interpretation-entry", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_five_dynasties"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["五代、十国和辽是同时存在的多套政治中心"].exists)
        let transition = app.staticTexts["宋的建立不是分裂在960年突然结束"]
        reach(transition, in: app, attempts: 24)
        XCTAssertTrue(transition.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 10)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v122-five-dynasties-interpretation-ending", app)
    }

    @MainActor func testV123FiveDynastiesBiographyHasSpecificRegionalReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "five_dynasties"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("马希范")
        XCTAssertTrue(app.buttons["search_person_fd_chu_xifan"].waitForExistence(timeout: 5))
        app.buttons["search_person_fd_chu_xifan"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        XCTAssertTrue(app.buttons["把人物放回区域社会"].waitForExistence(timeout: 5))
        app.buttons["把人物放回区域社会"].tap()
        XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "茶叶生产、商路")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不能只由“扩建长沙宫室")).firstMatch.exists)
        shot("v123-ma-xifan-regional-reading", app)
        for _ in 0..<12 { app.swipeUp() }
        XCTAssertTrue(app.buttons["资料与出处"].exists)
        shot("v123-ma-xifan-regional-reading-ending", app)
    }

    @MainActor func testV124FiveDynastiesBiographyUsesPersonSpecificEvidence() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "five_dynasties"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("关仝")
        XCTAssertTrue(app.buttons["search_person_fd_guan_tong"].waitForExistence(timeout: 5))
        app.buttons["search_person_fd_guan_tong"].tap()
        openArticle(in: app)

        app.buttons["articleContents"].tap()
        for title in ["身份、时间与政权", "决定发生在什么结构中", "哪些材料能够作证", "把人物放回区域社会", "史书如何塑造人物"] {
            XCTAssertTrue(app.buttons[title].exists, title)
        }
        app.buttons["决定发生在什么结构中"].tap()
        XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "创作、摹写、收藏")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertEqual(app.buttons["articleContents"].value as? String, "决定发生在什么结构中")
        shot("v124-guan-tong-specific-mechanism", app)
        XCTAssertFalse(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "宋军攻入广州")).firstMatch.exists)
        XCTAssertFalse(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "971年宋灭南汉")).firstMatch.exists)

        app.buttons["articleContents"].tap()
        app.buttons["哪些材料能够作证"].tap()
        XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "署名为关仝不自动等于真迹")).firstMatch.waitForExistence(timeout: 5))
        shot("v124-guan-tong-evidence-boundary", app)
    }

    @MainActor func testV125SongLiaoXiaJinInterpretationShowsParallelSystemsAndStagedConquest() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_song_liao_xia_jin"].waitForExistence(timeout: 5))
        reach(app.buttons["dynasty_song_liao_xia_jin"], in: app, attempts: 16)
        app.buttons["dynasty_song_liao_xia_jin"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_song_liao_xia_jin"].waitForExistence(timeout: 5))

        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        app.swipeUp()
        XCTAssertTrue(interpretation.isHittable)
        shot("v125-song-liao-xia-jin-interpretation-entry", app)
        interpretation.tap()

        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_song_liao_xia_jin"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["五条帝序不是一条宋朝主线"].exists)
        let transition = app.staticTexts["蒙古扩张不是一次完成的统一"]
        reach(transition, in: app, attempts: 26)
        XCTAssertTrue(transition.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 12)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v125-song-liao-xia-jin-interpretation-ending", app)
    }

    @MainActor func testV126LiaoMuzongReadingSeparatesCourtViolenceFromStateContinuity() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("耶律璟")
        XCTAssertTrue(app.buttons["search_person_s_liao_muzong"].waitForExistence(timeout: 5))
        app.buttons["search_person_s_liao_muzong"].tap()
        openArticle(in: app)

        app.buttons["articleContents"].tap()
        for title in ["政变后的十八年统治", "边境与宫廷是两条风险线", "国家没有因皇帝怠政停摆", "暴力记载不能替代社会史", "如何阅读《穆宗纪》"] {
            XCTAssertTrue(app.buttons[title].exists, title)
        }
        app.buttons["国家没有因皇帝怠政停摆"].tap()
        XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "制度拥有超出皇帝日常勤惰的惯性")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertEqual(app.buttons["articleContents"].value as? String, "国家没有因皇帝怠政停摆")
        shot("v126-liao-muzong-state-continuity", app)

        app.buttons["articleContents"].tap()
        app.buttons["如何阅读《穆宗纪》"].tap()
        XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "通俗绰号不是十世纪人的正式称号")).firstMatch.waitForExistence(timeout: 5))
        shot("v126-liao-muzong-source-boundary", app)
        reach(app.buttons["资料与出处"], in: app, attempts: 18)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v126-liao-muzong-reading-ending", app)
    }

    @MainActor func testV127WesternXiaRenzongReadingUsesLawAndDocumentEvidence() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("李仁孝")
        XCTAssertTrue(app.buttons["search_person_s_xia_renzong"].waitForExistence(timeout: 5))
        app.buttons["search_person_s_xia_renzong"].tap()
        openArticle(in: app)

        app.buttons["articleContents"].tap()
        for title in ["五十四年统治中的不同阶段", "学校科举不是简单汉化", "《天盛律令》怎样进入社会史", "任得敬分国危机", "繁荣评价必须看到材料偏差"] {
            XCTAssertTrue(app.buttons[title].exists, title)
        }
        app.buttons["《天盛律令》怎样进入社会史"].tap()
        XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "法典写明应然规则，不等于每条都在所有地区严格执行")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertEqual(app.buttons["articleContents"].value as? String, "《天盛律令》怎样进入社会史")
        shot("v127-western-xia-law-and-documents", app)

        app.buttons["articleContents"].tap()
        app.buttons["繁荣评价必须看到材料偏差"].tap()
        XCTAssertTrue(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不能把少数精品文物当作全民生活水平")).firstMatch.waitForExistence(timeout: 5))
        reach(app.buttons["资料与出处"], in: app, attempts: 18)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v127-western-xia-renzong-ending", app)
    }

    @MainActor func testV90ThinPeopleAndEmptyEventLensesHaveUsefulDepth() throws {
        let ming = XCUIApplication()
        ming.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        ming.launch()
        XCTAssertTrue(ming.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        ming.buttons["globalSearch"].tap()
        let mingSearch = ming.searchFields.firstMatch
        XCTAssertTrue(mingSearch.waitForExistence(timeout: 5)); mingSearch.tap(); mingSearch.typeText("朱由校")
        XCTAssertTrue(ming.buttons["search_person_youxiao"].waitForExistence(timeout: 5)); ming.buttons["search_person_youxiao"].tap()
        reach(ming.buttons["eventCategory_经济"], in: ming, attempts: 12); ming.buttons["eventCategory_经济"].tap()
        XCTAssertTrue(ming.staticTexts["辽饷、军费与天启财政"].waitForExistence(timeout: 5))
        XCTAssertFalse(ming.staticTexts["majorEventsRelatedContext"].exists)
        shot("v90-direct-economic-history", ming)
        ming.terminate()

        let context = XCUIApplication()
        context.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        context.launch()
        XCTAssertTrue(context.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        context.buttons["globalSearch"].tap()
        let contextSearch = context.searchFields.firstMatch
        XCTAssertTrue(contextSearch.waitForExistence(timeout: 5)); contextSearch.tap(); contextSearch.typeText("朱常洛")
        XCTAssertTrue(context.buttons["search_person_changluo"].waitForExistence(timeout: 5)); context.buttons["search_person_changluo"].tap()
        reach(context.buttons["eventCategory_军事"], in: context, attempts: 12); context.buttons["eventCategory_军事"].tap()
        XCTAssertTrue(context.staticTexts["majorEventsRelatedContext"].waitForExistence(timeout: 5))
        XCTAssertEqual(context.staticTexts["majorEventsRelatedContext"].label, "相关时代背景")
        XCTAssertFalse(context.staticTexts["eventTimeScope"].exists)
        let firstContextEvent = context.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "event_")).firstMatch
        XCTAssertTrue(firstContextEvent.waitForExistence(timeout: 5))
        XCTAssertTrue(firstContextEvent.isHittable)
        XCTAssertTrue(firstContextEvent.label.contains("1619"))
        shot("v90-related-period-history", context)
        context.terminate()

        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.buttons["globalSearch"].tap()
        let personSearch = person.searchFields.firstMatch
        XCTAssertTrue(personSearch.waitForExistence(timeout: 5)); personSearch.tap(); personSearch.typeText("赵德芳")
        XCTAssertTrue(person.buttons["search_person_s_zhaodefang"].waitForExistence(timeout: 5)); person.buttons["search_person_s_zhaodefang"].tap()
        XCTAssertTrue(person.buttons["articleEntry"].waitForExistence(timeout: 5)); person.buttons["articleEntry"].tap()
        XCTAssertTrue(person.buttons["articleContents"].waitForExistence(timeout: 5)); person.buttons["articleContents"].tap()
        for chapter in ["先确认身份与时间", "世系中的具体位置", "为什么值得单独阅读", "材料边界", "从关系图回到历史问题"] {
            XCTAssertTrue(person.buttons[chapter].exists)
        }
        person.buttons["材料边界"].tap()
        XCTAssertTrue(person.staticTexts["材料边界"].waitForExistence(timeout: 5))
        shot("v90-formerly-thin-person-reading", person)
    }

    @MainActor func testV91PeriodContextIsNotPresentedAsPersonalAction() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("李治")
        XCTAssertTrue(app.buttons["search_person_t_gaozong"].waitForExistence(timeout: 5)); app.buttons["search_person_t_gaozong"].tap()
        reach(app.buttons["eventCategory_经济"], in: app, attempts: 12); app.buttons["eventCategory_经济"].tap()
        let contextMarker = app.staticTexts.matching(NSPredicate(format: "identifier BEGINSWITH %@", "periodContext_")).firstMatch
        XCTAssertTrue(contextMarker.waitForExistence(timeout: 5))
        XCTAssertEqual(contextMarker.label, "同期背景")
        XCTAssertTrue(app.staticTexts["eventTimeScope"].label.hasPrefix("在位"))
        shot("v91-period-context-disclosure", app)
    }

    @MainActor func testV96EasternHanUsesCEReignMaterial() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("刘秀")
        XCTAssertTrue(app.buttons["search_person_han_guangwu"].waitForExistence(timeout: 5)); app.buttons["search_person_han_guangwu"].tap()
        reach(app.buttons["eventCategory_社会"], in: app, attempts: 12); app.buttons["eventCategory_社会"].tap()
        XCTAssertTrue(app.staticTexts["释放奴婢诏令与战后社会恢复"].waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["昭君出塞"].exists)
        XCTAssertFalse(app.staticTexts.matching(NSPredicate(format: "identifier BEGINSWITH %@", "periodContext_")).firstMatch.exists)
        shot("v96-eastern-han-social-history", app)
    }

    @MainActor func testV106DurableReignsAndFiveDynastiesReadingsAreDeep() throws {
        let song = XCUIApplication()
        song.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        song.launch()
        XCTAssertTrue(song.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        song.buttons["globalSearch"].tap()
        let songSearch = song.searchFields.firstMatch
        XCTAssertTrue(songSearch.waitForExistence(timeout: 5)); songSearch.tap(); songSearch.typeText("赵恒")
        XCTAssertTrue(song.buttons["search_person_s_zhenzong"].waitForExistence(timeout: 5)); song.buttons["search_person_s_zhenzong"].tap()
        reach(song.buttons["eventCategory_社会"], in: song, attempts: 12); song.buttons["eventCategory_社会"].tap()
        XCTAssertTrue(song.staticTexts["封禅、宫观营建与地方进献"].waitForExistence(timeout: 5))
        XCTAssertFalse(song.staticTexts["majorEventsRelatedContext"].exists)
        shot("v106-song-social-history", song)
        song.terminate()

        let five = XCUIApplication()
        five.launchArguments = ["--uitesting", "--ui-dynasty", "five_dynasties"]
        five.launch()
        XCTAssertTrue(five.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        five.buttons["globalSearch"].tap()
        let fiveSearch = five.searchFields.firstMatch
        XCTAssertTrue(fiveSearch.waitForExistence(timeout: 5)); fiveSearch.tap(); fiveSearch.typeText("朱温")
        XCTAssertTrue(five.buttons["search_person_fd_zhuwen"].waitForExistence(timeout: 5)); five.buttons["search_person_fd_zhuwen"].tap()
        XCTAssertTrue(five.buttons["articleEntry"].waitForExistence(timeout: 5)); five.buttons["articleEntry"].tap()
        XCTAssertTrue(five.buttons["articleContents"].waitForExistence(timeout: 5)); five.buttons["articleContents"].tap()
        XCTAssertTrue(five.buttons["从唐末军阀到后梁皇帝"].exists)
        five.buttons["从唐末军阀到后梁皇帝"].tap()
        XCTAssertTrue(five.staticTexts["从唐末军阀到后梁皇帝"].waitForExistence(timeout: 5))
        shot("v106-five-dynasties-sixth-layer", five)
    }

    @MainActor func testV107CorrectedChronologyIsVisibleInProduct() throws {
        let qi = XCUIApplication()
        qi.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        qi.launch()
        XCTAssertTrue(qi.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        qi.buttons["globalSearch"].tap()
        let qiSearch = qi.searchFields.firstMatch
        XCTAssertTrue(qiSearch.waitForExistence(timeout: 5)); qiSearch.tap(); qiSearch.typeText("萧赜")
        XCTAssertTrue(qi.buttons["search_person_ns_qi_wu"].waitForExistence(timeout: 5)); qi.buttons["search_person_ns_qi_wu"].tap()
        reach(qi.buttons["eventCategory_社会"], in: qi, attempts: 12); qi.buttons["eventCategory_社会"].tap()
        XCTAssertTrue(qi.staticTexts["永明八年调整却籍处置"].waitForExistence(timeout: 5))
        XCTAssertFalse(qi.staticTexts["检籍、却籍与户籍冲突"].exists)
        shot("v107-qi-registration-correction", qi)
        qi.terminate()

        let han = XCUIApplication()
        han.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        han.launch()
        XCTAssertTrue(han.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        han.buttons["globalSearch"].tap()
        let hanSearch = han.searchFields.firstMatch
        XCTAssertTrue(hanSearch.waitForExistence(timeout: 5)); hanSearch.tap(); hanSearch.typeText("刘秀")
        XCTAssertTrue(han.buttons["search_person_han_guangwu"].waitForExistence(timeout: 5)); han.buttons["search_person_han_guangwu"].tap()
        reach(han.buttons["eventCategory_文化"], in: han, attempts: 12); han.buttons["eventCategory_文化"].tap()
        XCTAssertTrue(han.staticTexts["建武五年修起洛阳太学"].waitForExistence(timeout: 5))
        shot("v107-guangwu-taixue-date", han)
    }

    @MainActor func testV108ThreeKingdomsReadingsArePersonSpecific() throws {
        let sun = XCUIApplication()
        sun.launchArguments = ["--uitesting", "--ui-dynasty", "three_kingdoms"]
        sun.launch()
        XCTAssertTrue(sun.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        sun.buttons["globalSearch"].tap()
        let sunSearch = sun.searchFields.firstMatch
        XCTAssertTrue(sunSearch.waitForExistence(timeout: 5)); sunSearch.tap(); sunSearch.typeText("孙策")
        XCTAssertTrue(sun.buttons["search_person_tk_sunce"].waitForExistence(timeout: 5)); sun.buttons["search_person_tk_sunce"].tap()
        XCTAssertTrue(sun.buttons["articleEntry"].waitForExistence(timeout: 5)); sun.buttons["articleEntry"].tap()
        XCTAssertTrue(sun.buttons["articleContents"].waitForExistence(timeout: 5)); sun.buttons["articleContents"].tap()
        for chapter in ["从袁术部下到渡江自立", "江东地方精英既合作也抵抗", "比较征服与治理"] {
            XCTAssertTrue(sun.buttons[chapter].exists)
        }
        XCTAssertFalse(sun.buttons["时代位置"].exists)
        sun.buttons["江东地方精英既合作也抵抗"].tap()
        XCTAssertTrue(sun.staticTexts["江东地方精英既合作也抵抗"].waitForExistence(timeout: 5))
        shot("v108-sun-ce-specific-reading", sun)
        sun.terminate()

        let ji = XCUIApplication()
        ji.launchArguments = ["--uitesting", "--ui-dynasty", "three_kingdoms"]
        ji.launch()
        XCTAssertTrue(ji.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        ji.buttons["globalSearch"].tap()
        let jiSearch = ji.searchFields.firstMatch
        XCTAssertTrue(jiSearch.waitForExistence(timeout: 5)); jiSearch.tap(); jiSearch.typeText("嵇康")
        XCTAssertTrue(ji.buttons["search_person_tk_jikang"].waitForExistence(timeout: 5)); ji.buttons["search_person_tk_jikang"].tap()
        XCTAssertTrue(ji.buttons["articleEntry"].waitForExistence(timeout: 5)); ji.buttons["articleEntry"].tap()
        XCTAssertTrue(ji.buttons["articleContents"].waitForExistence(timeout: 5)); ji.buttons["articleContents"].tap()
        XCTAssertTrue(ji.buttons["音乐、养生与名教批评"].exists)
        XCTAssertTrue(ji.buttons["广陵散与可确认事实"].exists)
        XCTAssertTrue(ji.buttons["思想、生活与政治不能拆开"].exists)
        shot("v108-ji-kang-specific-reading", ji)
    }

    @MainActor func testV128WesternXiaFinalRulerKeepsSourceUncertainty() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("李睍")
        XCTAssertTrue(app.buttons["search_person_s_xia_mozhu"].waitForExistence(timeout: 5)); app.buttons["search_person_s_xia_mozhu"].tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        for chapter in ["史书连姓名都没有同样保存", "中兴府被围的一年", "投降、死亡与材料分歧", "王朝结束不等于人口消失", "如何书写1227年"] {
            XCTAssertTrue(app.buttons[chapter].exists)
        }
        app.buttons["投降、死亡与材料分歧"].tap()
        XCTAssertTrue(app.staticTexts["投降、死亡与材料分歧"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "各材料存在差异")).firstMatch.waitForExistence(timeout: 5))
        shot("v128-western-xia-surrender-source-boundary", app)
        app.buttons["articleContents"].tap()
        app.buttons["王朝结束不等于人口消失"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "并未随国号一同消失")).firstMatch.waitForExistence(timeout: 5))
        reach(app.buttons["资料与出处"], in: app, attempts: 15)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        shot("v128-western-xia-after-conquest", app)
    }

    @MainActor func testV129EarlyJinReadingsSeparatePolicyFromMoralJudgment() throws {
        let hailing = XCUIApplication()
        hailing.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        hailing.launch()
        XCTAssertTrue(hailing.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        hailing.buttons["globalSearch"].tap()
        let search = hailing.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("完颜亮")
        XCTAssertTrue(hailing.buttons["search_person_s_jin_hailing"].waitForExistence(timeout: 5)); hailing.buttons["search_person_s_jin_hailing"].tap()
        for category in ["政治", "军事", "文化", "经济", "社会"] {
            XCTAssertTrue(hailing.buttons["eventCategory_" + category].exists, category)
        }
        openArticle(in: hailing)
        hailing.buttons["articleContents"].tap()
        for chapter in ["夺位者如何集中皇权", "1153年迁都中都", "正隆官制与国家重组", "内迁猛安与土地压力", "1161年败局不只是一场采石"] {
            XCTAssertTrue(hailing.buttons[chapter].exists, chapter)
        }
        hailing.buttons["内迁猛安与土地压力"].tap()
        XCTAssertTrue(hailing.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "四十猛安")).firstMatch.waitForExistence(timeout: 5))
        shot("v129-hailing-migration-evidence", hailing)
        hailing.terminate()

        let shizong = XCUIApplication()
        shizong.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        shizong.launch()
        XCTAssertTrue(shizong.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        shizong.buttons["globalSearch"].tap()
        let shizongSearch = shizong.searchFields.firstMatch
        XCTAssertTrue(shizongSearch.waitForExistence(timeout: 5)); shizongSearch.tap(); shizongSearch.typeText("完颜雍")
        XCTAssertTrue(shizong.buttons["search_person_s_jin_shizong"].waitForExistence(timeout: 5)); shizong.buttons["search_person_s_jin_shizong"].tap()
        openArticle(in: shizong)
        shizong.buttons["articleContents"].tap()
        XCTAssertTrue(shizong.buttons["女真文字、学校与双语碑"].exists)
        XCTAssertTrue(shizong.buttons["猛安谋克困境与“小尧舜”"].exists)
        shizong.buttons["女真文字、学校与双语碑"].tap()
        XCTAssertTrue(shizong.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "得胜陀")).firstMatch.waitForExistence(timeout: 5))
        reach(shizong.buttons["资料与出处"], in: shizong, attempts: 18)
        XCTAssertTrue(shizong.buttons["资料与出处"].isHittable)
        shot("v129-shizong-bilingual-stele", shizong)
    }

    @MainActor func testV130LateJinReadingsKeepCollapseChronologyAndEvidenceBoundaries() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "song_liao_xia_jin"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("完颜守绪")
        XCTAssertTrue(app.buttons["search_person_s_jin_aizong"].waitForExistence(timeout: 5)); app.buttons["search_person_s_jin_aizong"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        for chapter in ["继承的是开封防御圈", "联夏、联宋为何都很困难", "三峰山之后主力怎样崩解", "开封围城到蔡州孤城", "自缢、传位与1234年亡国"] {
            XCTAssertTrue(app.buttons[chapter].exists, chapter)
        }
        app.buttons["开封围城到蔡州孤城"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "粮荒、疫病")).firstMatch.waitForExistence(timeout: 5))
        shot("v130-aizong-kaifeng-to-caizhou", app)

        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertTrue(app.buttons["清除文本"].waitForExistence(timeout: 5)); app.buttons["清除文本"].tap()
        let secondSearch = app.searchFields.firstMatch
        XCTAssertTrue(secondSearch.waitForExistence(timeout: 5)); secondSearch.tap(); secondSearch.typeText("完颜承麟")
        XCTAssertTrue(app.buttons["search_person_s_jin_modi"].waitForExistence(timeout: 5)); app.buttons["search_person_s_jin_modi"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        XCTAssertTrue(app.buttons["城破时序为何难以精确到分钟"].exists)
        app.buttons["城破时序为何难以精确到分钟"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不足以支持")).firstMatch.waitForExistence(timeout: 5))
        reach(app.buttons["资料与出处"], in: app, attempts: 18)
        shot("v130-modi-time-evidence-boundary", app)
    }

    @MainActor func testV131EarlyMongolKhansSeparateEmpireFormationFromYuanDynasty() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "yuan"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("铁木真")
        XCTAssertTrue(app.buttons["search_person_y_genghis"].waitForExistence(timeout: 5)); app.buttons["search_person_y_genghis"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        for chapter in ["1206年以前，权力怎样形成", "千户、护卫与命令如何落地", "攻金不是一次战役完成的征服", "西征连接欧亚，也摧毁许多城市", "1227年的死亡留下什么继承难题"] {
            XCTAssertTrue(app.buttons[chapter].exists, chapter)
        }
        app.buttons["攻金不是一次战役完成的征服"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "金朝并未随即灭亡")).firstMatch.waitForExistence(timeout: 5))
        shot("v131-genghis-jin-war-boundary", app)

        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertTrue(app.buttons["清除文本"].waitForExistence(timeout: 5)); app.buttons["清除文本"].tap()
        let secondSearch = app.searchFields.firstMatch
        XCTAssertTrue(secondSearch.waitForExistence(timeout: 5)); secondSearch.tap(); secondSearch.typeText("蒙哥")
        XCTAssertTrue(app.buttons["search_person_y_mongke"].waitForExistence(timeout: 5)); app.buttons["search_person_y_mongke"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        XCTAssertTrue(app.buttons["钓鱼城前后的死因与继承断裂"].exists)
        app.buttons["钓鱼城前后的死因与继承断裂"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "无争议定论")).firstMatch.waitForExistence(timeout: 5))
        reach(app.buttons["资料与出处"], in: app, attempts: 18)
        shot("v131-mongke-death-source-boundary", app)
    }

    @MainActor func testV132MidYuanSuccessionSeparatesChildRuleFromActualDecisionMakers() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "yuan"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("阿速吉八")
        XCTAssertTrue(app.buttons["search_person_y_ragibagh"].waitForExistence(timeout: 5)); app.buttons["search_person_y_ragibagh"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        for chapter in ["名字、年龄和本纪为什么都不完整", "上都不是临时搭起的营帐", "大都为什么能另立图帖睦尔", "关隘和军粮决定短朝长度", "失败以后，材料为何突然沉默"] {
            XCTAssertTrue(app.buttons[chapter].exists, chapter)
        }
        app.buttons["失败以后，材料为何突然沉默"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不足以把其中一种写成确定结局")).firstMatch.waitForExistence(timeout: 5))
        shot("v132-ragibagh-source-silence", app)

        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertTrue(app.buttons["清除文本"].waitForExistence(timeout: 5)); app.buttons["清除文本"].tap()
        let secondSearch = app.searchFields.firstMatch
        XCTAssertTrue(secondSearch.waitForExistence(timeout: 5)); secondSearch.tap(); secondSearch.typeText("懿璘质班")
        XCTAssertTrue(app.buttons["search_person_y_rinchinbal"].waitForExistence(timeout: 5)); app.buttons["search_person_y_rinchinbal"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        XCTAssertTrue(app.buttons["登极诏不能当作幼帝亲自施政"].exists)
        app.buttons["登极诏不能当作幼帝亲自施政"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是幼帝本人理解财政和农政的证据")).firstMatch.waitForExistence(timeout: 5))
        reach(app.buttons["资料与出处"], in: app, attempts: 18)
        shot("v132-rinchinbal-child-rule-agency", app)
    }

    @MainActor func testV133LateYuanReadingsConnectRiverLaborRegionalArmiesAndNorthernYuan() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "yuan"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("贾鲁")
        XCTAssertTrue(app.buttons["search_person_y_jia_lu"].waitForExistence(timeout: 5)); app.buttons["search_person_y_jia_lu"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        for chapter in ["治河以前，他先处理过仓粮和漕运", "黄河不是1351年才突然决口", "疏、浚、塞、筑如何在数月内衔接", "十五万民夫之外还有谁承担河工", "河工与红巾军之间不能只画一条直线"] {
            XCTAssertTrue(app.buttons[chapter].exists, chapter)
        }
        app.buttons["河工与红巾军之间不能只画一条直线"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能替代对灾荒、税役、钞法贬值")).firstMatch.waitForExistence(timeout: 5))
        shot("v133-jia-lu-river-rebellion-boundary", app)

        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertTrue(app.buttons["清除文本"].waitForExistence(timeout: 5)); app.buttons["清除文本"].tap()
        let secondSearch = app.searchFields.firstMatch
        XCTAssertTrue(secondSearch.waitForExistence(timeout: 5)); secondSearch.tap(); secondSearch.typeText("扩廓帖木儿")
        XCTAssertTrue(app.buttons["search_person_y_koke_temur"].waitForExistence(timeout: 5)); app.buttons["search_person_y_koke_temur"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        XCTAssertTrue(app.buttons["1368年以后为什么仍要继续讲他"].exists)
        app.buttons["1368年以后为什么仍要继续讲他"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "元朝失去中原首都和全国性统治")).firstMatch.waitForExistence(timeout: 5))
        reach(app.buttons["资料与出处"], in: app, attempts: 18)
        shot("v133-koke-temur-northern-yuan-continuity", app)
    }

    @MainActor func testV134YuanMingTransitionConnectsHanSongReadingToMaterialEvidence() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "yuan"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("韩林儿")
        XCTAssertTrue(app.buttons["search_person_han"].waitForExistence(timeout: 5)); app.buttons["search_person_han"].tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        for chapter in ["父亲的世系主张如何落到儿子身上", "龙凤政权不是一句口号", "朱元璋为什么曾使用龙凤纪年", "从汴梁到安丰，他能决定多少事务", "1366年溺亡：事实与幕后推断要分开"] {
            XCTAssertTrue(app.buttons[chapter].exists, chapter)
        }
        app.buttons["1366年溺亡：事实与幕后推断要分开"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能把幕后命令视为无争议事实")).firstMatch.waitForExistence(timeout: 5))
        reach(app.buttons["资料与出处"], in: app, attempts: 18)
        shot("v134-han-liner-death-evidence-boundary", app)

        app.navigationBars.buttons.element(boundBy: 0).tap()
        app.navigationBars.buttons.element(boundBy: 0).tap()
        XCTAssertTrue(app.buttons["清除文本"].waitForExistence(timeout: 5)); app.buttons["清除文本"].tap()
        let secondSearch = app.searchFields.firstMatch
        XCTAssertTrue(secondSearch.waitForExistence(timeout: 5)); secondSearch.tap(); secondSearch.typeText("管军万户府印")
        let seal = app.buttons["search_object_v134_obj_han_song_seal"]
        XCTAssertTrue(seal.waitForExistence(timeout: 5)); seal.tap()
        XCTAssertTrue(app.staticTexts["韩宋管军万户府印"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "中书礼部造")).firstMatch.waitForExistence(timeout: 5))
        reach(app.buttons["资料与出处"], in: app, attempts: 14)
        shot("v134-han-song-seal-material-evidence", app)
    }

    @MainActor func testV135MingMacroConnectsStateHouseholdsMoneyAndLongTransition() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reach(app.buttons["dynasty_ming"], in: app, attempts: 20); app.buttons["dynasty_ming"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_ming"].waitForExistence(timeout: 5))
        let guide = app.buttons["dynastyInterpretation_ming"]
        reach(guide, in: app, attempts: 20); guide.tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationPage_ming"].waitForExistence(timeout: 5))
        for section in ["ming-transition", "ming-households", "ming-beijing", "ming-silver", "ming-crisis"] {
            XCTAssertTrue(app.descendants(matching: .any)["dynastyInterpretationSection_" + section].exists, section)
        }
        let silver = app.staticTexts["从一贯宝钞到一锭金花银"]
        reach(silver, in: app, attempts: 30)
        XCTAssertTrue(silver.isHittable)
        shot("v135-ming-paper-to-silver-guide", app)
        reach(app.buttons["资料与出处"], in: app, attempts: 30); app.buttons["资料与出处"].tap()
        let sources = app.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_"))
        XCTAssertGreaterThanOrEqual(sources.count, 10)
        let last = sources.element(boundBy: sources.count - 1)
        reach(last, in: app, attempts: 24); app.swipeUp()
        XCTAssertLessThanOrEqual(last.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v135-ming-guide-source-footer", app)

        app.terminate()
        let searchApp = XCUIApplication()
        searchApp.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        searchApp.launch()
        XCTAssertTrue(searchApp.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        searchApp.buttons["globalSearch"].tap()
        let search = searchApp.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("金花银")
        let object = searchApp.buttons["search_object_v135_obj_flower_silver"]
        XCTAssertTrue(object.waitForExistence(timeout: 5)); object.tap()
        XCTAssertTrue(searchApp.staticTexts["万历十六年金花银"].waitForExistence(timeout: 5))
        XCTAssertTrue(searchApp.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能代表全国各地")).firstMatch.exists)
        reach(searchApp.buttons["资料与出处"], in: searchApp, attempts: 18)
        shot("v135-flower-silver-evidence-boundary", searchApp)
    }

    @MainActor func testV136HongwuPeopleConnectPortraitInstitutionsAndEvidenceBoundaries() throws {
        let ma = XCUIApplication()
        ma.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        ma.launch()
        XCTAssertTrue(ma.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        ma.buttons["globalSearch"].tap()
        let maSearch = ma.searchFields.firstMatch
        XCTAssertTrue(maSearch.waitForExistence(timeout: 5)); maSearch.tap(); maSearch.typeText("马皇后")
        let maResult = ma.buttons["search_person_ma"]
        XCTAssertTrue(maResult.waitForExistence(timeout: 5)); maResult.tap()
        XCTAssertTrue(ma.buttons["portraitEntry"].exists)
        XCTAssertTrue(ma.buttons["articleEntry"].waitForExistence(timeout: 5)); ma.buttons["articleEntry"].tap()
        XCTAssertTrue(ma.buttons["articleContents"].waitForExistence(timeout: 5)); ma.buttons["articleContents"].tap()
        for chapter in ["郭子兴家中的养女", "军队背后的衣食与家属", "皇帝震怒时的缓冲", "从灾荒到学生家属", "画像与贤后记忆"] {
            XCTAssertTrue(ma.buttons[chapter].exists)
        }
        ma.buttons["画像与贤后记忆"].tap()
        XCTAssertTrue(ma.staticTexts["画像与贤后记忆"].waitForExistence(timeout: 5))
        XCTAssertTrue(ma.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能用来断定真实容貌")).firstMatch.exists)
        shot("v136-ma-portrait-evidence", ma)
        ma.terminate()

        let hu = XCUIApplication()
        hu.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        hu.launch()
        XCTAssertTrue(hu.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        hu.buttons["globalSearch"].tap()
        let huSearch = hu.searchFields.firstMatch
        XCTAssertTrue(huSearch.waitForExistence(timeout: 5)); huSearch.tap(); huSearch.typeText("胡惟庸")
        let huResult = hu.buttons["search_person_m136_huweiyong"]
        XCTAssertTrue(huResult.waitForExistence(timeout: 5)); huResult.tap()
        XCTAssertTrue(hu.buttons["articleEntry"].waitForExistence(timeout: 5)); hu.buttons["articleEntry"].tap()
        XCTAssertTrue(hu.buttons["articleContents"].waitForExistence(timeout: 5)); hu.buttons["articleContents"].tap()
        XCTAssertTrue(hu.buttons["人死之后，案情仍在扩大"].exists)
        hu.buttons["人死之后，案情仍在扩大"].tap()
        XCTAssertTrue(hu.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "后出的证词不能无条件倒推")).firstMatch.waitForExistence(timeout: 5))
        reach(hu.buttons["资料与出处"], in: hu, attempts: 24); hu.buttons["资料与出处"].tap()
        let sourceRows = hu.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_"))
        XCTAssertGreaterThanOrEqual(sourceRows.count, 2)
        let lastSource = sourceRows.element(boundBy: sourceRows.count - 1)
        reach(lastSource, in: hu, attempts: 18); hu.swipeUp()
        XCTAssertLessThanOrEqual(lastSource.frame.maxY, hu.tabBars.firstMatch.frame.minY)
        shot("v136-hu-case-source-footer", hu)
    }

    @MainActor func testV137JianwenYongleReadingsExposeViolenceLaborAndVoyageLimits() throws {
        let fang = XCUIApplication()
        fang.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        fang.launch()
        XCTAssertTrue(fang.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        fang.buttons["globalSearch"].tap()
        let fangSearch = fang.searchFields.firstMatch
        XCTAssertTrue(fangSearch.waitForExistence(timeout: 5)); fangSearch.tap(); fangSearch.typeText("方孝孺")
        let fangResult = fang.buttons["search_person_m40_fangxiaoru"]
        XCTAssertTrue(fangResult.waitForExistence(timeout: 5)); fangResult.tap()
        XCTAssertTrue(fang.buttons["articleEntry"].waitForExistence(timeout: 5)); fang.buttons["articleEntry"].tap()
        XCTAssertTrue(fang.buttons["articleContents"].waitForExistence(timeout: 5)); fang.buttons["articleContents"].tap()
        for chapter in ["宋濂门下的地方学者", "建文新政的文字与制度", "文章进入战争指挥", "拒写诏书的政治含义", "“诛十族”之外的证据边界"] {
            XCTAssertTrue(fang.buttons[chapter].exists, chapter)
        }
        fang.buttons["“诛十族”之外的证据边界"].tap()
        XCTAssertTrue(fang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "并非都能由同时代材料确认")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(fang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "放回叙事中心")).firstMatch.exists)
        shot("v137-fangxiaoru-evidence-boundary", fang)
        fang.terminate()

        let zheng = XCUIApplication()
        zheng.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        zheng.launch()
        XCTAssertTrue(zheng.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        zheng.buttons["globalSearch"].tap()
        let zhengSearch = zheng.searchFields.firstMatch
        XCTAssertTrue(zhengSearch.waitForExistence(timeout: 5)); zhengSearch.tap(); zhengSearch.typeText("郑和")
        let zhengResult = zheng.buttons["search_person_m40_zhenghe"]
        XCTAssertTrue(zhengResult.waitForExistence(timeout: 5)); zhengResult.tap()
        XCTAssertTrue(zheng.buttons["articleEntry"].waitForExistence(timeout: 5)); zheng.buttons["articleEntry"].tap()
        XCTAssertTrue(zheng.buttons["articleContents"].waitForExistence(timeout: 5)); zheng.buttons["articleContents"].tap()
        XCTAssertTrue(zheng.buttons["船队由谁供养"].exists)
        XCTAssertTrue(zheng.buttons["礼仪背后也有武力"].exists)
        zheng.buttons["礼仪背后也有武力"].tap()
        XCTAssertTrue(zheng.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "完全和平同样不准确")).firstMatch.waitForExistence(timeout: 5))
        shot("v137-zhenghe-conflict-boundary", zheng)
    }

    @MainActor func testV138RenxuanReadingsConnectLocalGovernmentAndMilitaryLimits() throws {
        let kuang = XCUIApplication()
        kuang.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        kuang.launch()
        XCTAssertTrue(kuang.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        kuang.buttons["globalSearch"].tap()
        let kuangSearch = kuang.searchFields.firstMatch
        XCTAssertTrue(kuangSearch.waitForExistence(timeout: 5)); kuangSearch.tap(); kuangSearch.typeText("况钟")
        let kuangResult = kuang.buttons["search_person_m138_kuangzhong"]
        XCTAssertTrue(kuangResult.waitForExistence(timeout: 5)); kuangResult.tap()
        XCTAssertTrue(kuang.buttons["articleEntry"].waitForExistence(timeout: 5)); kuang.buttons["articleEntry"].tap()
        XCTAssertTrue(kuang.buttons["articleContents"].waitForExistence(timeout: 5)); kuang.buttons["articleContents"].tap()
        for chapter in ["从吏员出身到治理大府", "严惩胥吏不等于现代法治", "军籍和田赋都要回到具体家庭", "同周忱把减赋写进账本", "百姓请留背后是长期任职的稀缺"] {
            XCTAssertTrue(kuang.buttons[chapter].exists, chapter)
        }
        kuang.buttons["严惩胥吏不等于现代法治"].tap()
        XCTAssertTrue(kuang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能把即时处死包装成高效治理")).firstMatch.waitForExistence(timeout: 5))
        shot("v138-kuangzhong-justice-boundary", kuang)
        reach(kuang.buttons["资料与出处"], in: kuang, attempts: 30); kuang.buttons["资料与出处"].tap()
        let kuangSources = kuang.buttons.matching(NSPredicate(format: "identifier BEGINSWITH %@", "source_"))
        XCTAssertGreaterThanOrEqual(kuangSources.count, 2)
        let kuangLast = kuangSources.element(boundBy: kuangSources.count - 1)
        reach(kuangLast, in: kuang, attempts: 20); kuang.swipeUp()
        XCTAssertLessThanOrEqual(kuangLast.frame.maxY, kuang.tabBars.firstMatch.frame.minY)
        shot("v138-kuangzhong-source-footer", kuang)
        kuang.terminate()

        let zhang = XCUIApplication()
        zhang.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        zhang.launch()
        XCTAssertTrue(zhang.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        zhang.buttons["globalSearch"].tap()
        let zhangSearch = zhang.searchFields.firstMatch
        XCTAssertTrue(zhangSearch.waitForExistence(timeout: 5)); zhangSearch.tap(); zhangSearch.typeText("张辅")
        let zhangResult = zhang.buttons["search_person_m138_zhangfu"]
        XCTAssertTrue(zhangResult.waitForExistence(timeout: 5)); zhangResult.tap()
        XCTAssertTrue(zhang.buttons["articleEntry"].waitForExistence(timeout: 5)); zhang.buttons["articleEntry"].tap()
        XCTAssertTrue(zhang.buttons["articleContents"].waitForExistence(timeout: 5)); zhang.buttons["articleContents"].tap()
        XCTAssertTrue(zhang.buttons["进入交阯后的战果数字需要降温"].exists)
        XCTAssertTrue(zhang.buttons["随军并不等于能够指挥"].exists)
        zhang.buttons["随军并不等于能够指挥"].tap()
        XCTAssertTrue(zhang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能假定只要让老将发言就必然获胜")).firstMatch.waitForExistence(timeout: 5))
        shot("v138-zhangfu-command-boundary", zhang)
    }

    @MainActor func testV140TianshunChenghuaMigrationAndSurveillance() throws {
        let yuan = XCUIApplication()
        yuan.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        yuan.launch()
        XCTAssertTrue(yuan.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let yuanSearchButton = yuan.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(yuanSearchButton.waitForExistence(timeout: 5)); yuanSearchButton.tap()
        let yuanSearch = yuan.searchFields.firstMatch
        XCTAssertTrue(yuanSearch.waitForExistence(timeout: 5)); yuanSearch.tap(); yuanSearch.typeText("原杰")
        let yuanResult = yuan.buttons["search_person_m140_yuanjie"]
        XCTAssertTrue(yuanResult.waitForExistence(timeout: 5)); yuanResult.tap()
        XCTAssertTrue(yuan.buttons["articleEntry"].waitForExistence(timeout: 5)); yuan.buttons["articleEntry"].tap()
        XCTAssertTrue(yuan.buttons["articleContents"].waitForExistence(timeout: 5)); yuan.buttons["articleContents"].tap()
        XCTAssertTrue(yuan.buttons["走进山溪之后，流民第一次被成规模登记"].exists)
        XCTAssertTrue(yuan.buttons["设郧阳府不是画一条新边界"].exists)
        yuan.buttons["走进山溪之后，流民第一次被成规模登记"].tap()
        XCTAssertTrue(yuan.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是无遗漏人口普查")).firstMatch.waitForExistence(timeout: 5))
        shot("v140-yuanjie-registration-boundary", yuan)
        yuan.terminate()

        let wang = XCUIApplication()
        wang.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        wang.launch()
        XCTAssertTrue(wang.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let wangSearchButton = wang.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(wangSearchButton.waitForExistence(timeout: 5)); wangSearchButton.tap()
        let wangSearch = wang.searchFields.firstMatch
        XCTAssertTrue(wangSearch.waitForExistence(timeout: 5)); wangSearch.tap(); wangSearch.typeText("汪直")
        let wangResult = wang.buttons["search_person_m40_wangzhi"]
        XCTAssertTrue(wangResult.waitForExistence(timeout: 5)); wangResult.tap()
        XCTAssertTrue(wang.buttons["articleEntry"].waitForExistence(timeout: 5)); wang.buttons["articleEntry"].tap()
        XCTAssertTrue(wang.buttons["articleContents"].waitForExistence(timeout: 5)); wang.buttons["articleContents"].tap()
        XCTAssertTrue(wang.buttons["一次宫禁事件怎样催生新的侦缉渠道"].exists)
        XCTAssertTrue(wang.buttons["边功让侦缉、人事与军令结成网络"].exists)
        wang.buttons["一次宫禁事件怎样催生新的侦缉渠道"].tap()
        XCTAssertTrue(wang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "西厂不是汪直私人凭空建立")).firstMatch.waitForExistence(timeout: 5))
        shot("v140-wangzhi-imperial-authorization", wang)
    }

    @MainActor func testV141LateChenghuaHongzhiAppointmentsAndPolicyKnowledge() throws {
        let li = XCUIApplication()
        li.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        li.launch()
        XCTAssertTrue(li.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let liSearchButton = li.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(liSearchButton.waitForExistence(timeout: 5)); liSearchButton.tap()
        let liSearch = li.searchFields.firstMatch
        XCTAssertTrue(liSearch.waitForExistence(timeout: 5)); liSearch.tap(); liSearch.typeText("李孜省")
        let liResult = li.buttons["search_person_m141_lizisheng"]
        XCTAssertTrue(liResult.waitForExistence(timeout: 5)); liResult.tap()
        XCTAssertTrue(li.buttons["articleEntry"].waitForExistence(timeout: 5)); li.buttons["articleEntry"].tap()
        XCTAssertTrue(li.buttons["articleContents"].waitForExistence(timeout: 5)); li.buttons["articleContents"].tap()
        XCTAssertTrue(li.buttons["传奉不是一张同质名单"].exists)
        XCTAssertTrue(li.buttons["弘治追责与证据边界"].exists)
        li.buttons["传奉不是一张同质名单"].tap()
        XCTAssertTrue(li.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "制度缺陷在于没有公开考试")).firstMatch.waitForExistence(timeout: 5))
        shot("v141-lizisheng-appointment-boundary", li)
        li.terminate()

        let qiu = XCUIApplication()
        qiu.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        qiu.launch()
        XCTAssertTrue(qiu.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let qiuSearchButton = qiu.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(qiuSearchButton.waitForExistence(timeout: 5)); qiuSearchButton.tap()
        let qiuSearch = qiu.searchFields.firstMatch
        XCTAssertTrue(qiuSearch.waitForExistence(timeout: 5)); qiuSearch.tap(); qiuSearch.typeText("丘濬")
        let qiuResult = qiu.buttons["search_person_m42_qiujun"]
        XCTAssertTrue(qiuResult.waitForExistence(timeout: 5)); qiuResult.tap()
        XCTAssertTrue(qiu.buttons["articleEntry"].waitForExistence(timeout: 5)); qiu.buttons["articleEntry"].tap()
        XCTAssertTrue(qiu.buttons["articleContents"].waitForExistence(timeout: 5)); qiu.buttons["articleContents"].tap()
        XCTAssertTrue(qiu.buttons["《大学衍义补》补了什么"].exists)
        qiu.buttons["刊行、摘议与执行之间"].tap()
        XCTAssertTrue(qiu.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不等于每条落地")).firstMatch.waitForExistence(timeout: 5))
        reach(qiu.buttons["资料与出处"], in: qiu, attempts: 24)
        shot("v141-qiujun-policy-execution-boundary", qiu)
    }

    @MainActor func testV142HongzhiGovernanceConnectsAppointmentsRiverAndSoldierPay() throws {
        let wang = XCUIApplication()
        wang.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        wang.launch()
        XCTAssertTrue(wang.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let wangSearchButton = wang.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(wangSearchButton.waitForExistence(timeout: 5)); wangSearchButton.tap()
        let wangSearch = wang.searchFields.firstMatch
        XCTAssertTrue(wangSearch.waitForExistence(timeout: 5)); wangSearch.tap(); wangSearch.typeText("王恕")
        let wangResult = wang.buttons["search_person_m142_wangshu"]
        XCTAssertTrue(wangResult.waitForExistence(timeout: 5)); wangResult.tap()
        XCTAssertTrue(wang.buttons["articleEntry"].waitForExistence(timeout: 5)); wang.buttons["articleEntry"].tap()
        XCTAssertTrue(wang.buttons["articleContents"].waitForExistence(timeout: 5)); wang.buttons["articleContents"].tap()
        XCTAssertTrue(wang.buttons["白粮、上供与隐藏在正额外的成本"].exists)
        wang.buttons["先发赈粮，再补行政程序"].tap()
        XCTAssertTrue(wang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能推定所有粮食都准确到户")).firstMatch.waitForExistence(timeout: 5))
        shot("v142-wangshu-emergency-relief-boundary", wang)
        wang.terminate()

        let liu = XCUIApplication()
        liu.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        liu.launch()
        XCTAssertTrue(liu.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let liuSearchButton = liu.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(liuSearchButton.waitForExistence(timeout: 5)); liuSearchButton.tap()
        let liuSearch = liu.searchFields.firstMatch
        XCTAssertTrue(liuSearch.waitForExistence(timeout: 5)); liuSearch.tap(); liuSearch.typeText("刘大夏")
        let liuResult = liu.buttons["search_person_m142_liudaxia"]
        XCTAssertTrue(liuResult.waitForExistence(timeout: 5)); liuResult.tap()
        XCTAssertTrue(liu.buttons["articleEntry"].waitForExistence(timeout: 5)); liu.buttons["articleEntry"].tap()
        XCTAssertTrue(liu.buttons["articleContents"].waitForExistence(timeout: 5)); liu.buttons["articleContents"].tap()
        XCTAssertTrue(liu.buttons["张秋治河先处理水势"].exists)
        liu.buttons["军士贫困来自制度之外的侵扣"].tap()
        XCTAssertTrue(liu.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "账面待遇与实得收入的差距")).firstMatch.waitForExistence(timeout: 5))
        reach(liu.buttons["资料与出处"], in: liu, attempts: 26)
        shot("v142-liudaxia-soldier-pay-and-footer", liu)
    }

    @MainActor func testV143ZhengdeGovernanceConnectsCourtAccessArmiesAndSuccession() throws {
        let yang = XCUIApplication()
        yang.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        yang.launch()
        XCTAssertTrue(yang.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let yangSearchButton = yang.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(yangSearchButton.waitForExistence(timeout: 5)); yangSearchButton.tap()
        let yangSearch = yang.searchFields.firstMatch
        XCTAssertTrue(yangSearch.waitForExistence(timeout: 5)); yangSearch.tap(); yangSearch.typeText("杨廷和")
        let yangResult = yang.buttons["search_person_m143_yangtinghe"]
        XCTAssertTrue(yangResult.waitForExistence(timeout: 5)); yangResult.tap()
        XCTAssertTrue(yang.buttons["articleEntry"].waitForExistence(timeout: 5)); yang.buttons["articleEntry"].tap()
        XCTAssertTrue(yang.buttons["articleContents"].waitForExistence(timeout: 5)); yang.buttons["articleContents"].tap()
        XCTAssertTrue(yang.buttons["巡幸期间的反对意见为何经常失效"].exists)
        XCTAssertTrue(yang.buttons["无嗣去世后的第一件事是同时控制名分与军队"].exists)
        yang.buttons["无嗣去世后的第一件事是同时控制名分与军队"].tap()
        XCTAssertTrue(yang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "三者缺一")).firstMatch.waitForExistence(timeout: 5))
        shot("v143-yangtinghe-succession-and-armies", yang)
        yang.terminate()

        let zhu = XCUIApplication()
        zhu.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        zhu.launch()
        XCTAssertTrue(zhu.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let zhuSearchButton = zhu.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(zhuSearchButton.waitForExistence(timeout: 5)); zhuSearchButton.tap()
        let zhuSearch = zhu.searchFields.firstMatch
        XCTAssertTrue(zhuSearch.waitForExistence(timeout: 5)); zhuSearch.tap(); zhuSearch.typeText("朱宸濠")
        let zhuResult = zhu.buttons["search_person_m143_zhuchenhao"]
        XCTAssertTrue(zhuResult.waitForExistence(timeout: 5)); zhuResult.tap()
        XCTAssertTrue(zhu.buttons["articleEntry"].waitForExistence(timeout: 5)); zhu.buttons["articleEntry"].tap()
        XCTAssertTrue(zhu.buttons["articleContents"].waitForExistence(timeout: 5)); zhu.buttons["articleContents"].tap()
        XCTAssertTrue(zhu.buttons["先分清明初宁王朱权与正德宁王朱宸濠"].exists)
        XCTAssertTrue(zhu.buttons["进献网络为什么会让预警到不了皇帝面前"].exists)
        zhu.buttons["进献网络为什么会让预警到不了皇帝面前"].tap()
        XCTAssertTrue(zhu.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "缺少让多路报告交叉验证的机制")).firstMatch.waitForExistence(timeout: 5))
        reach(zhu.buttons["资料与出处"], in: zhu, attempts: 28)
        shot("v143-zhuchenhao-warning-network-and-footer", zhu)
    }

    @MainActor func testV144JiajingGovernanceConnectsHetaoFrontierAndEvidenceLimits() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let searchButton = app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(searchButton.waitForExistence(timeout: 5)); searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("曾铣")
        let result = app.buttons["search_person_m144_zengxian"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        XCTAssertTrue(app.buttons["六万兵与五十日粮是方案参数，不是已经动员"].exists)
        app.buttons["无证受贿指控被改造成死刑依据"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能证明复套必胜")).firstMatch.waitForExistence(timeout: 5))
        reach(app.buttons["资料与出处"], in: app, attempts: 28)
        shot("v144-zengxian-hetao-evidence-and-footer", app)
        app.terminate()

        let weng = XCUIApplication()
        weng.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        weng.launch()
        XCTAssertTrue(weng.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let wengSearchButton = weng.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(wengSearchButton.waitForExistence(timeout: 5)); wengSearchButton.tap()
        let wengSearch = weng.searchFields.firstMatch
        XCTAssertTrue(wengSearch.waitForExistence(timeout: 5)); wengSearch.tap(); wengSearch.typeText("翁万达")
        let wengResult = weng.buttons["search_person_m144_wengwanda"]
        XCTAssertTrue(wengResult.waitForExistence(timeout: 5)); wengResult.tap()
        XCTAssertTrue(weng.buttons["articleEntry"].waitForExistence(timeout: 5)); weng.buttons["articleEntry"].tap()
        XCTAssertTrue(weng.buttons["articleContents"].waitForExistence(timeout: 5)); weng.buttons["articleContents"].tap()
        XCTAssertTrue(weng.buttons["墙、堡、墩台只有和守军道路结合才是防线"].exists)
        weng.buttons["多次建议贡市，是试图给战争加入可控替代项"].tap()
        XCTAssertTrue(weng.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "完全堵塞交易同样会放大走私")).firstMatch.waitForExistence(timeout: 5))
        shot("v144-wengwanda-frontier-system", weng)
    }

    @MainActor func testV145LongqingTransitionConnectsTrainingDiplomacyAndMarkets() throws {
        let wang = XCUIApplication()
        wang.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        wang.launch()
        XCTAssertTrue(wang.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let searchButton = wang.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(searchButton.waitForExistence(timeout: 5)); searchButton.tap()
        let search = wang.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("王崇古")
        let result = wang.buttons["search_person_m41_wangchonggu"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(wang.buttons["articleEntry"].waitForExistence(timeout: 5)); wang.buttons["articleEntry"].tap()
        XCTAssertTrue(wang.buttons["articleContents"].waitForExistence(timeout: 5)); wang.buttons["articleContents"].tap()
        XCTAssertTrue(wang.buttons["封号之外，贡额、市场和驻兵才让制度能够运行"].exists)
        wang.buttons["把贡市当作休整，不把它写成永久和平保证"].tap()
        XCTAssertTrue(wang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是民族和解的终点")).firstMatch.waitForExistence(timeout: 5))
        reach(wang.buttons["资料与出处"], in: wang, attempts: 28)
        shot("v145-wangchonggu-market-rules-and-footer", wang)
        wang.terminate()

        let bahan = XCUIApplication()
        bahan.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        bahan.launch()
        XCTAssertTrue(bahan.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let bahanSearchButton = bahan.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(bahanSearchButton.waitForExistence(timeout: 5)); bahanSearchButton.tap()
        let bahanSearch = bahan.searchFields.firstMatch
        XCTAssertTrue(bahanSearch.waitForExistence(timeout: 5)); bahanSearch.tap(); bahanSearch.typeText("把汉那吉")
        let bahanResult = bahan.buttons["search_person_m145_bahannaji"]
        XCTAssertTrue(bahanResult.waitForExistence(timeout: 5)); bahanResult.tap()
        XCTAssertTrue(bahan.buttons["articleEntry"].waitForExistence(timeout: 5)); bahan.buttons["articleEntry"].tap()
        XCTAssertTrue(bahan.buttons["articleContents"].waitForExistence(timeout: 5)); bahan.buttons["articleContents"].tap()
        XCTAssertTrue(bahan.buttons["被授指挥使既是保护，也是明朝控制身份的方式"].exists)
        bahan.buttons["偶发事件能开启谈判，不代表和平只靠一个人"].tap()
        XCTAssertTrue(bahan.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是封贡唯一作者")).firstMatch.waitForExistence(timeout: 5))
        shot("v145-bahannaji-agency-and-source-limits", bahan)
    }

    @MainActor func testV146CoastalActorsAndLimitedMoonPortOpening() throws {
        let wang = XCUIApplication()
        wang.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        wang.launch()
        XCTAssertTrue(wang.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let searchButton = wang.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(searchButton.waitForExistence(timeout: 5)); searchButton.tap()
        let search = wang.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("王直")
        let result = wang.buttons["search_person_m146_wangzhi_mariner"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(wang.buttons["articleEntry"].waitForExistence(timeout: 5)); wang.buttons["articleEntry"].tap()
        XCTAssertTrue(wang.buttons["articleContents"].waitForExistence(timeout: 5)); wang.buttons["articleContents"].tap()
        XCTAssertTrue(wang.buttons["先区分王直与成化朝西厂汪直"].exists)
        wang.buttons["先区分王直与成化朝西厂汪直"].tap()
        XCTAssertTrue(wang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是同一人")).firstMatch.waitForExistence(timeout: 5))
        wang.buttons["articleContents"].tap()
        wang.buttons["“市通则商”不是免罪公式，开放也必须保留治安与司法"].tap()
        XCTAssertTrue(wang.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不把“倭寇”自动翻译成一个民族")).firstMatch.waitForExistence(timeout: 5))
        reach(wang.buttons["资料与出处"], in: wang, attempts: 30)
        shot("v146-wangzhi-disambiguation-and-source-boundary", wang)
        wang.terminate()

        let port = XCUIApplication()
        port.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        port.launch()
        XCTAssertTrue(port.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let portSearchButton = port.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(portSearchButton.waitForExistence(timeout: 5)); portSearchButton.tap()
        let portSearch = port.searchFields.firstMatch
        XCTAssertTrue(portSearch.waitForExistence(timeout: 5)); portSearch.tap(); portSearch.typeText("月港有限开海")
        let portResult = port.buttons["search_event_v2l_sea"]
        XCTAssertTrue(portResult.waitForExistence(timeout: 5)); portResult.tap()
        XCTAssertTrue(port.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "对日贸易仍被禁止")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(port.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是全国、全航线的全面解禁")).firstMatch.exists)
        reach(port.buttons["资料与出处"], in: port, attempts: 16); port.buttons["资料与出处"].tap()
        XCTAssertTrue(port.buttons["source_v146_scsio_month_port"].waitForExistence(timeout: 5))
        shot("v146-moon-port-limits-and-sources", port)
    }

    @MainActor func testV147EarlyWanliGovernanceConnectsCourtTaxAndOrdinaryBurden() throws {
        let dowager = XCUIApplication()
        dowager.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        dowager.launch()
        XCTAssertTrue(dowager.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let searchButton = dowager.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(searchButton.waitForExistence(timeout: 5)); searchButton.tap()
        let search = dowager.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("李太后")
        let result = dowager.buttons["search_person_m147_litaihou"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(dowager.buttons["articleEntry"].waitForExistence(timeout: 5)); dowager.buttons["articleEntry"].tap()
        XCTAssertTrue(dowager.buttons["articleContents"].waitForExistence(timeout: 5)); dowager.buttons["articleContents"].tap()
        XCTAssertTrue(dowager.buttons["授权张居正与冯保，不等于太后独自统治"].exists)
        dowager.buttons["授权张居正与冯保，不等于太后独自统治"].tap()
        XCTAssertTrue(dowager.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "三者与幼帝构成合作网络")).firstMatch.waitForExistence(timeout: 5))
        reach(dowager.buttons["资料与出处"], in: dowager, attempts: 30)
        dowager.buttons["资料与出处"].tap()
        let dowagerSource = dowager.buttons["source_v147_ms114"]
        reach(dowagerSource, in: dowager, attempts: 8)
        XCTAssertTrue(dowagerSource.isHittable)
        shot("v147-li-dowager-coalition-and-sources", dowager)
        dowager.terminate()

        let tax = XCUIApplication()
        tax.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        tax.launch()
        XCTAssertTrue(tax.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let taxSearchButton = tax.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(taxSearchButton.waitForExistence(timeout: 5)); taxSearchButton.tap()
        let taxSearch = tax.searchFields.firstMatch
        XCTAssertTrue(taxSearch.waitForExistence(timeout: 5)); taxSearch.tap(); taxSearch.typeText("一条鞭合并赋役")
        let taxResult = tax.buttons["search_event_v147_one_whip"]
        XCTAssertTrue(taxResult.waitForExistence(timeout: 5)); taxResult.tap()
        XCTAssertTrue(tax.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "没有自动消灭粮长")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(tax.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "银价、地区差异和额外摊派")).firstMatch.exists)
        reach(tax.buttons["资料与出处"], in: tax, attempts: 16); tax.buttons["资料与出处"].tap()
        let taxSource = tax.buttons["source_v2l_ms78"]
        reach(taxSource, in: tax, attempts: 8)
        XCTAssertTrue(taxSource.isHittable)
        shot("v147-one-whip-burden-and-sources", tax)
    }

    @MainActor func testV148WanliWarAndTaxReadingsExposeLogisticsAndEvidenceLimits() throws {
        let war = XCUIApplication()
        war.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        war.launch()
        XCTAssertTrue(war.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let warSearchButton = war.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(warSearchButton.waitForExistence(timeout: 5)); warSearchButton.tap()
        let warSearch = war.searchFields.firstMatch
        XCTAssertTrue(warSearch.waitForExistence(timeout: 5)); warSearch.tap(); warSearch.typeText("李如松")
        let warResult = war.buttons["search_person_m148_lirusong"]
        XCTAssertTrue(warResult.waitForExistence(timeout: 5)); warResult.tap()
        XCTAssertTrue(war.buttons["articleEntry"].waitForExistence(timeout: 5)); war.buttons["articleEntry"].tap()
        XCTAssertTrue(war.buttons["articleContents"].waitForExistence(timeout: 5)); war.buttons["articleContents"].tap()
        let byeokje = war.buttons["碧蹄馆不是英雄受挫，而是情报与兵种的系统警告"]
        XCTAssertTrue(byeokje.exists); byeokje.tap()
        XCTAssertTrue(war.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "雨后稻田又限制骑兵")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(war.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能从一次败仗直接推论")).firstMatch.exists)
        reach(war.buttons["资料与出处"], in: war, attempts: 32); war.buttons["资料与出处"].tap()
        let warSource = war.buttons["source_v148_ms238"]
        reach(warSource, in: war, attempts: 8); XCTAssertTrue(warSource.isHittable)
        shot("v148-byeokjegwan-logistics-and-source-boundary", war)
        war.terminate()

        let tax = XCUIApplication()
        tax.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        tax.launch()
        XCTAssertTrue(tax.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let taxSearchButton = tax.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(taxSearchButton.waitForExistence(timeout: 5)); taxSearchButton.tap()
        let taxSearch = tax.searchFields.firstMatch
        XCTAssertTrue(taxSearch.waitForExistence(timeout: 5)); taxSearch.tap(); taxSearch.typeText("陈奉")
        let taxResult = tax.buttons["search_person_m148_chenfeng"]
        XCTAssertTrue(taxResult.waitForExistence(timeout: 5)); taxResult.tap()
        XCTAssertTrue(tax.buttons["articleEntry"].waitForExistence(timeout: 5)); tax.buttons["articleEntry"].tap()
        XCTAssertTrue(tax.buttons["articleContents"].waitForExistence(timeout: 5)); tax.buttons["articleContents"].tap()
        let disclosure = tax.buttons["告密机制让住宅、商路和墓葬都可能成为征收对象"]
        XCTAssertTrue(disclosure.exists); disclosure.tap()
        XCTAssertTrue(tax.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "被指者再承担证明没有的成本")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(tax.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不知道何物会被重新定义")).firstMatch.exists)
        reach(tax.buttons["资料与出处"], in: tax, attempts: 32); tax.buttons["资料与出处"].tap()
        let taxSource = tax.buttons["source_v148_ms237"]
        reach(taxSource, in: tax, attempts: 8); XCTAssertTrue(taxSource.isHittable)
        shot("v148-tax-informants-and-urban-burden", tax)
    }

    @MainActor func testV149SarhuReadingsConnectCommandTerrainAndContestedMemory() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let searchButton = app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(searchButton.waitForExistence(timeout: 5)); searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("杨镐")
        let result = app.buttons["search_person_m149_yanghao"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let fourRoutes = app.buttons["四路在地图上合围，实际却无法同时抵达"]
        XCTAssertTrue(fourRoutes.exists); fourRoutes.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "没有可靠的即时通信")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "纸面包围反而成为兵力分散")).firstMatch.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 32); app.buttons["资料与出处"].tap()
        let source = app.buttons["source_v149_ms259"]
        reach(source, in: app, attempts: 8); XCTAssertTrue(source.isHittable); app.swipeUp()
        shot("v149-sarhu-four-routes-and-command-limits", app)
        app.terminate()

        let border = XCUIApplication()
        border.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        border.launch()
        XCTAssertTrue(border.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let borderSearchButton = border.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(borderSearchButton.waitForExistence(timeout: 5)); borderSearchButton.tap()
        let borderSearch = border.searchFields.firstMatch
        XCTAssertTrue(borderSearch.waitForExistence(timeout: 5)); borderSearch.tap(); borderSearch.typeText("李永芳")
        let borderResult = border.buttons["search_person_m149_liyongfang"]
        XCTAssertTrue(borderResult.waitForExistence(timeout: 5)); borderResult.tap()
        XCTAssertTrue(border.buttons["articleEntry"].waitForExistence(timeout: 5)); border.buttons["articleEntry"].tap()
        XCTAssertTrue(border.buttons["articleContents"].waitForExistence(timeout: 5)); border.buttons["articleContents"].tap()
        let memory = border.buttons["明清两种官修叙事分别需要‘失节’与‘识时’"]
        XCTAssertTrue(memory.exists); memory.tap()
        XCTAssertTrue(border.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "两种评价都服务王朝正统")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(border.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不使用‘汉奸’一词替代具体责任")).firstMatch.exists)
        reach(border.buttons["资料与出处"], in: border, attempts: 32); border.buttons["资料与出处"].tap()
        let borderSource = border.buttons["source_v149_qsg231"]
        reach(borderSource, in: border, attempts: 8); XCTAssertTrue(borderSource.isHittable); border.swipeUp()
        shot("v149-fushun-surrender-and-two-court-memories", border)
    }

    @MainActor func testV150LiaoshenGuangningConnectsCommandRefugeesAndSeaSupply() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let searchButton = app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(searchButton.waitForExistence(timeout: 5)); searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("袁应泰")
        let result = app.buttons["search_person_m150_yuanyingtai"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let relief = app.buttons["招纳饥困蒙古人群，既是救济也是边防实验"]
        XCTAssertTrue(relief.exists); relief.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能把来投群体整体写成预谋者")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "没有完成制度化的高风险选择")).firstMatch.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 32); app.buttons["资料与出处"].tap()
        let source = app.buttons["source_v149_ms259"]
        reach(source, in: app, attempts: 8); XCTAssertTrue(source.isHittable); app.swipeUp()
        shot("v150-liaoyang-relief-security-and-source-boundary", app)
        app.terminate()

        let sea = XCUIApplication()
        sea.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        sea.launch()
        XCTAssertTrue(sea.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let seaSearchButton = sea.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(seaSearchButton.waitForExistence(timeout: 5)); seaSearchButton.tap()
        let seaSearch = sea.searchFields.firstMatch
        XCTAssertTrue(seaSearch.waitForExistence(timeout: 5)); seaSearch.tap(); seaSearch.typeText("毛文龙")
        let seaResult = sea.buttons["search_person_m150_maowenlong"]
        XCTAssertTrue(seaResult.waitForExistence(timeout: 5)); seaResult.tap()
        XCTAssertTrue(sea.buttons["articleEntry"].waitForExistence(timeout: 5)); sea.buttons["articleEntry"].tap()
        XCTAssertTrue(sea.buttons["articleContents"].waitForExistence(timeout: 5)); sea.buttons["articleContents"].tap()
        let island = sea.buttons["皮岛不是孤立军营，而是由流民、军士、商运组成的岛屿社会"]
        XCTAssertTrue(island.exists); island.tap()
        XCTAssertTrue(sea.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "把流民一概算作战兵，又会夸大兵力")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(sea.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "难民安置和跨海财政")).firstMatch.exists)
        reach(sea.buttons["资料与出处"], in: sea, attempts: 32); sea.buttons["资料与出处"].tap()
        let seaSource = sea.buttons["source_v150_ms22"]
        reach(seaSource, in: sea, attempts: 8); XCTAssertTrue(seaSource.isHittable); sea.swipeUp()
        shot("v150-dongjiang-refugees-and-sea-supply", sea)
    }

    @MainActor func testV151NingyuanNingjinConnectsOrganizationRefugeesAndDistributedCredit() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let searchButton = app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(searchButton.waitForExistence(timeout: 5)); searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("孙承宗")
        let result = app.buttons["search_person_m40_sunchengzong"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let organization = app.buttons["宁远不是一句‘用炮守城’，而是一张专业分工表"]
        XCTAssertTrue(organization.exists); organization.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "把这张分工表还原")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "避免把功劳全部压在一名主帅或一件武器上")).firstMatch.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 32); app.buttons["资料与出处"].tap()
        let source = app.buttons["source_v151_dpm_artillery"]
        reach(source, in: app, attempts: 8); XCTAssertTrue(source.isHittable); app.swipeUp()
        shot("v151-ningyuan-organization-and-artillery-chain", app)
        app.terminate()

        let frontier = XCUIApplication()
        frontier.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        frontier.launch()
        XCTAssertTrue(frontier.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let frontierSearchButton = frontier.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(frontierSearchButton.waitForExistence(timeout: 5)); frontierSearchButton.tap()
        let frontierSearch = frontier.searchFields.firstMatch
        XCTAssertTrue(frontierSearch.waitForExistence(timeout: 5)); frontierSearch.tap(); frontierSearch.typeText("赵率教")
        let frontierResult = frontier.buttons["search_person_m151_zhaolvjiao"]
        XCTAssertTrue(frontierResult.waitForExistence(timeout: 5)); frontierResult.tap()
        XCTAssertTrue(frontier.buttons["articleEntry"].waitForExistence(timeout: 5)); frontier.buttons["articleEntry"].tap()
        XCTAssertTrue(frontier.buttons["articleContents"].waitForExistence(timeout: 5)); frontier.buttons["articleContents"].tap()
        let tuntian = frontier.buttons["给牛种、选壮者为兵，前屯把救济、生产与军事编组连在一起"]
        XCTAssertTrue(tuntian.exists); tuntian.tap()
        XCTAssertTrue(frontier.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "把受救助者纳入军役和边镇管理")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(frontier.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "功绩叙事没有充分回答")).firstMatch.exists)
        reach(frontier.buttons["资料与出处"], in: frontier, attempts: 32); frontier.buttons["资料与出处"].tap()
        let frontierSource = frontier.buttons["source_v151_ms271"]
        reach(frontierSource, in: frontier, attempts: 8); XCTAssertTrue(frontierSource.isHittable); frontier.swipeUp()
        shot("v151-qiantun-refugees-tuntian-and-military-service", frontier)
    }

    @MainActor func testV152JisiCrisisConnectsWartimeProcedurePayAndCivilianCosts() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let searchButton = app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(searchButton.waitForExistence(timeout: 5)); searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("成基命")
        let result = app.buttons["search_person_m152_chengjiming"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let arrest = app.buttons["平台捕袁时两次请慎重，理由首先是敌军仍在城下"]
        XCTAssertTrue(arrest.exists); arrest.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "司法复核需要时间")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "结果祖大寿当场恐惧")).firstMatch.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 32); app.buttons["资料与出处"].tap()
        let source = app.buttons["source_v152_ms251"]
        reach(source, in: app, attempts: 8); XCTAssertTrue(source.isHittable); app.swipeUp()
        shot("v152-wartime-arrest-procedure-and-command-break", app)
        app.terminate()

        let pay = XCUIApplication()
        pay.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        pay.launch()
        XCTAssertTrue(pay.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let paySearchButton = pay.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(paySearchButton.waitForExistence(timeout: 5)); paySearchButton.tap()
        let paySearch = pay.searchFields.firstMatch
        XCTAssertTrue(paySearch.waitForExistence(timeout: 5)); paySearch.tap(); paySearch.typeText("耿如杞")
        let payResult = pay.buttons["search_person_m152_gengrugi"]
        XCTAssertTrue(payResult.waitForExistence(timeout: 5)); payResult.tap()
        XCTAssertTrue(pay.buttons["articleEntry"].waitForExistence(timeout: 5)); pay.buttons["articleEntry"].tap()
        XCTAssertTrue(pay.buttons["articleContents"].waitForExistence(timeout: 5)); pay.buttons["articleContents"].tap()
        let redeployment = pay.buttons["通州、昌平、良乡连续改驻，驻地未定便无法按旧规领饷"]
        XCTAssertTrue(redeployment.exists); redeployment.tap()
        XCTAssertTrue(pay.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "财政程序却以稳定汛地为前提")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(pay.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能让士兵吃饱或居民免遭抢掠")).firstMatch.exists)
        reach(pay.buttons["资料与出处"], in: pay, attempts: 32); pay.buttons["资料与出处"].tap()
        let paySource = pay.buttons["source_v152_ms248"]
        reach(paySource, in: pay, attempts: 8); XCTAssertTrue(paySource.isHittable); pay.swipeUp()
        shot("v152-redeployment-pay-breakdown-and-civilian-cost", pay)
    }

    @MainActor func testV153LateChongzhenConnectsTuntianSongjinAndSecretPeace() throws {
        let tuntian = XCUIApplication()
        tuntian.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        tuntian.launch()
        XCTAssertTrue(tuntian.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let searchButton = tuntian.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(searchButton.waitForExistence(timeout: 5)); searchButton.tap()
        let search = tuntian.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("孙传庭")
        let result = tuntian.buttons["search_person_m153_sunchuanting"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(tuntian.buttons["articleEntry"].waitForExistence(timeout: 5)); tuntian.buttons["articleEntry"].tap()
        XCTAssertTrue(tuntian.buttons["articleContents"].waitForExistence(timeout: 5)); tuntian.buttons["articleContents"].tap()
        let chapter = tuntian.buttons["关中屯田既补军食，也把卫所田地归属重新推到台前"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(tuntian.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "田归豪右、军存虚籍")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(tuntian.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能当成土地改革的全面成功")).firstMatch.exists)
        openChapterSources("v153_st1", in: tuntian)
        let source = tuntian.descendants(matching: .any)["source_v153_ms262"]
        XCTAssertTrue(source.waitForExistence(timeout: 3)); tuntian.swipeUp()
        shot("v153-tuntian-garrison-land-and-army-supply", tuntian)
        tuntian.terminate()

        let peace = XCUIApplication()
        peace.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        peace.launch()
        XCTAssertTrue(peace.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let peaceSearchButton = peace.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch
        XCTAssertTrue(peaceSearchButton.waitForExistence(timeout: 5)); peaceSearchButton.tap()
        let peaceSearch = peace.searchFields.firstMatch
        XCTAssertTrue(peaceSearch.waitForExistence(timeout: 5)); peaceSearch.tap(); peaceSearch.typeText("陈新甲")
        let peaceResult = peace.buttons["search_person_m153_chenxinjia"]
        XCTAssertTrue(peaceResult.waitForExistence(timeout: 5)); peaceResult.tap()
        XCTAssertTrue(peace.buttons["articleEntry"].waitForExistence(timeout: 5)); peace.buttons["articleEntry"].tap()
        XCTAssertTrue(peace.buttons["articleContents"].waitForExistence(timeout: 5)); peace.buttons["articleContents"].tap()
        let leak = peace.buttons["和议泄露以后，处分变成皇帝与大臣共同遮蔽责任的出口"]
        XCTAssertTrue(leak.exists); leak.tap()
        XCTAssertTrue(peace.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "秘密往返数十道手诏")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(peace.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "泄密不等于和议由他一人发起")).firstMatch.exists)
        openChapterSources("v153_cx4", in: peace)
        let peaceSource = peace.descendants(matching: .any)["source_v153_ms257"]
        XCTAssertTrue(peaceSource.waitForExistence(timeout: 3)); peace.swipeUp()
        shot("v153-secret-peace-leak-and-shared-responsibility", peace)
    }

    @MainActor func testV154SouthernMingShowsOverlappingSequenceAndSouthwestNetwork() throws {
        let sequence = XCUIApplication()
        sequence.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        sequence.launch()
        XCTAssertTrue(sequence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        sequence.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(sequence.staticTexts["successionGroup_北京明廷"].waitForExistence(timeout: 5))
        let southern = sequence.staticTexts["successionGroup_南明政权"]
        reach(southern, in: sequence, attempts: 26)
        XCTAssertTrue(southern.exists)
        XCTAssertTrue(sequence.buttons["succession_m154_hg_seq"].exists)
        XCTAssertTrue(sequence.buttons["succession_m154_lw_seq"].exists)
        XCTAssertTrue(sequence.buttons["succession_m154_sw_seq"].exists)
        XCTAssertTrue(sequence.buttons["succession_m154_yl_seq"].exists)
        shot("v154-southern-ming-overlapping-succession", sequence)
        sequence.terminate()

        let reading = XCUIApplication()
        reading.launchArguments = ["--uitesting", "--ui-dynasty", "ming"]
        reading.launch()
        XCTAssertTrue(reading.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reading.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = reading.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("李定国")
        let result = reading.buttons["search_person_m154_lidingguo"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(reading.buttons["articleEntry"].waitForExistence(timeout: 5)); reading.buttons["articleEntry"].tap()
        XCTAssertTrue(reading.buttons["articleContents"].waitForExistence(timeout: 5)); reading.buttons["articleContents"].tap()
        let chapter = reading.buttons["桂林与衡州战役打破清军连续胜利的叙事"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(reading.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能直接拼成精确战报")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v154_ld2", in: reading)
        XCTAssertTrue(reading.descendants(matching: .any)["source_v154_qsg234"].waitForExistence(timeout: 3))
        reading.swipeUp()
        shot("v154-li-dingguo-victory-and-evidence-boundary", reading)
    }

    @MainActor func testV155EarlyKangxiConnectsFeudatoriesMaritimeTradeAndTaiwan() throws {
        let maritime = XCUIApplication()
        maritime.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        maritime.launch()
        XCTAssertTrue(maritime.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        maritime.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = maritime.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("郑经")
        let result = maritime.buttons["search_person_m155_zhengjing"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(maritime.buttons["articleEntry"].waitForExistence(timeout: 5)); maritime.buttons["articleEntry"].tap()
        XCTAssertTrue(maritime.buttons["articleContents"].waitForExistence(timeout: 5)); maritime.buttons["articleContents"].tap()
        let trade = maritime.buttons["贸易、糖鹿皮与海外银铜维持了被禁海包围的财政"]
        XCTAssertTrue(trade.exists); trade.tap()
        XCTAssertTrue(maritime.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "马尼拉海关")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v155_zj3", in: maritime)
        XCTAssertTrue(maritime.descendants(matching: .any)["source_v155_tw_trade"].waitForExistence(timeout: 3))
        maritime.swipeUp()
        shot("v155-zheng-jing-maritime-trade", maritime)
        maritime.terminate()

        let feudatory = XCUIApplication()
        feudatory.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        feudatory.launch()
        XCTAssertTrue(feudatory.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        feudatory.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let feudatorySearch = feudatory.searchFields.firstMatch
        XCTAssertTrue(feudatorySearch.waitForExistence(timeout: 5)); feudatorySearch.tap(); feudatorySearch.typeText("尚可喜")
        let feudatoryResult = feudatory.buttons["search_person_q_shangkexi"]
        XCTAssertTrue(feudatoryResult.waitForExistence(timeout: 5)); feudatoryResult.tap()
        XCTAssertTrue(feudatory.buttons["articleEntry"].waitForExistence(timeout: 5)); feudatory.buttons["articleEntry"].tap()
        XCTAssertTrue(feudatory.buttons["articleContents"].waitForExistence(timeout: 5)); feudatory.buttons["articleContents"].tap()
        let finance = feudatory.buttons["平南藩拥有军队、税目和地方影响，不只是一个荣誉爵位"]
        XCTAssertTrue(finance.exists); finance.tap()
        XCTAssertTrue(feudatory.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "盐埠、渡税、市舶")).firstMatch.waitForExistence(timeout: 5))
        shot("v155-shang-kexi-feudatory-finance", feudatory)
    }

    @MainActor func testV156MiddleKangxiSeparatesBorderLogisticsAndNamesakes() throws {
        let border = XCUIApplication()
        border.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        border.launch()
        XCTAssertTrue(border.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        border.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = border.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("萨布素")
        let result = border.buttons["search_person_q156_sabsu"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(border.buttons["articleEntry"].waitForExistence(timeout: 5)); border.buttons["articleEntry"].tap()
        XCTAssertTrue(border.buttons["articleContents"].waitForExistence(timeout: 5)); border.buttons["articleContents"].tap()
        let albazin = border.buttons["两次雅克萨行动从速攻转向围困，补给比一次冲锋更重要"]
        XCTAssertTrue(albazin.exists); albazin.tap()
        XCTAssertTrue(border.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "马匹分地饲养、冬季藏船")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v156_sa3", in: border)
        XCTAssertTrue(border.descendants(matching: .any)["source_v156_qsg280"].waitForExistence(timeout: 3))
        border.swipeUp()
        shot("v156-sabsu-albazin-logistics", border)
        border.terminate()

        let namesake = XCUIApplication()
        namesake.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        namesake.launch()
        XCTAssertTrue(namesake.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        namesake.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let namesakeSearch = namesake.searchFields.firstMatch
        XCTAssertTrue(namesakeSearch.waitForExistence(timeout: 5)); namesakeSearch.tap(); namesakeSearch.typeText("于成龙")
        XCTAssertTrue(namesake.buttons["search_person_q_yuchenglong"].waitForExistence(timeout: 5))
        let riverOfficial = namesake.buttons["search_person_q156_yuchenglong_river"]
        XCTAssertTrue(riverOfficial.waitForExistence(timeout: 5)); riverOfficial.tap()
        XCTAssertTrue(namesake.buttons["articleEntry"].waitForExistence(timeout: 5)); namesake.buttons["articleEntry"].tap()
        XCTAssertTrue(namesake.buttons["articleContents"].waitForExistence(timeout: 5)); namesake.buttons["articleContents"].tap()
        let identity = namesake.buttons["同名造成最持久的误读：字振甲的汉军河臣不是山西于成龙"]
        XCTAssertTrue(identity.exists); identity.tap()
        XCTAssertTrue(namesake.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "若把二人合并")).firstMatch.waitForExistence(timeout: 5))
        namesake.swipeUp()
        shot("v156-two-yu-chenglongs-separated", namesake)
    }

    @MainActor func testV157YongzhengConnectsDisasterReportingAndCoercedConfession() throws {
        let localGovernment = XCUIApplication()
        localGovernment.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        localGovernment.launch()
        XCTAssertTrue(localGovernment.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        localGovernment.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = localGovernment.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("田文镜")
        let result = localGovernment.buttons["search_person_q157_tianwenjing"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(localGovernment.buttons["articleEntry"].waitForExistence(timeout: 5)); localGovernment.buttons["articleEntry"].tap()
        XCTAssertTrue(localGovernment.buttons["articleContents"].waitForExistence(timeout: 5)); localGovernment.buttons["articleContents"].tap()
        let disaster = localGovernment.buttons["瞒灾与鬻卖子女击穿了考成数字，皇帝信任也未提供全知"]
        XCTAssertTrue(disaster.exists); disaster.tap()
        XCTAssertTrue(localGovernment.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "祥符、封丘")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(localGovernment.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "鬻卖子女")).firstMatch.exists)
        openChapterSources("v157_tw5", in: localGovernment)
        XCTAssertTrue(localGovernment.descendants(matching: .any)["source_v40q_qsg294"].waitForExistence(timeout: 3))
        localGovernment.swipeUp()
        shot("v157-tian-wenjing-disaster-reporting", localGovernment)
        localGovernment.terminate()

        let testimony = XCUIApplication()
        testimony.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        testimony.launch()
        XCTAssertTrue(testimony.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        testimony.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let testimonySearch = testimony.searchFields.firstMatch
        XCTAssertTrue(testimonySearch.waitForExistence(timeout: 5)); testimonySearch.tap(); testimonySearch.typeText("曾静")
        let testimonyResult = testimony.buttons["search_person_q157_zengjing"]
        XCTAssertTrue(testimonyResult.waitForExistence(timeout: 5)); testimonyResult.tap()
        XCTAssertTrue(testimony.buttons["articleEntry"].waitForExistence(timeout: 5)); testimony.buttons["articleEntry"].tap()
        XCTAssertTrue(testimony.buttons["articleContents"].waitForExistence(timeout: 5)); testimony.buttons["articleContents"].tap()
        let interrogation = testimony.buttons["假意盟誓、逮捕与审讯决定了现存口供如何形成"]
        XCTAssertTrue(interrogation.exists); interrogation.tap()
        XCTAssertTrue(testimony.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能按自由辩论理解")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v157_zj3", in: testimony)
        XCTAssertTrue(testimony.descendants(matching: .any)["source_v157_dpm_zengjing"].waitForExistence(timeout: 3))
        testimony.swipeUp()
        shot("v157-zeng-jing-interrogation-evidence", testimony)
    }

    @MainActor func testV158EarlyQianlongShowsRiverLabourAndAllianceBreakdown() throws {
        let river = XCUIApplication()
        river.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        river.launch()
        XCTAssertTrue(river.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        river.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = river.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("高斌")
        let result = river.buttons["search_person_q158_gaobin"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(river.buttons["articleEntry"].waitForExistence(timeout: 5)); river.buttons["articleEntry"].tap()
        XCTAssertTrue(river.buttons["articleContents"].waitForExistence(timeout: 5)); river.buttons["articleContents"].tap()
        let labour = river.buttons["六成民工的纸面分配揭示河工由谁真正抬土"]
        XCTAssertTrue(labour.exists); labour.tap()
        XCTAssertTrue(river.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "沿河家庭")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(river.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "工食")).firstMatch.exists)
        openChapterSources("v158_gb3", in: river)
        XCTAssertTrue(river.descendants(matching: .any)["source_v158_qsg310"].waitForExistence(timeout: 3))
        river.swipeUp()
        shot("v158-gao-bin-river-labour", river)
        river.terminate()

        let alliance = XCUIApplication()
        alliance.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        alliance.launch()
        XCTAssertTrue(alliance.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        alliance.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let allianceSearch = alliance.searchFields.firstMatch
        XCTAssertTrue(allianceSearch.waitForExistence(timeout: 5)); allianceSearch.tap(); allianceSearch.typeText("阿睦尔撒纳")
        let allianceResult = alliance.buttons["search_person_q158_amursana"]
        XCTAssertTrue(allianceResult.waitForExistence(timeout: 5)); allianceResult.tap()
        XCTAssertTrue(alliance.buttons["articleEntry"].waitForExistence(timeout: 5)); alliance.buttons["articleEntry"].tap()
        XCTAssertTrue(alliance.buttons["articleContents"].waitForExistence(timeout: 5)); alliance.buttons["articleContents"].tap()
        let fourKhans = alliance.buttons["四汗方案拒绝其统领要求，使潜在矛盾公开化"]
        XCTAssertTrue(fourKhans.exists); fourKhans.tap()
        XCTAssertTrue(alliance.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不等于为随后的战争开脱")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v158_am3", in: alliance)
        XCTAssertTrue(alliance.descendants(matching: .any)["source_v158_qsg312"].waitForExistence(timeout: 3))
        alliance.swipeUp()
        shot("v158-amursana-four-khans-alliance-breakdown", alliance)
    }

    @MainActor func testV159MiddleLateQianlongSeparatesLocalVoicesAndCoercedEvidence() throws {
        let taiwan = XCUIApplication()
        taiwan.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        taiwan.launch()
        XCTAssertTrue(taiwan.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        taiwan.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = taiwan.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("林爽文")
        let result = taiwan.buttons["search_person_q159_linshuangwen"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(taiwan.buttons["articleEntry"].waitForExistence(timeout: 5)); taiwan.buttons["articleEntry"].tap()
        XCTAssertTrue(taiwan.buttons["articleContents"].waitForExistence(timeout: 5)); taiwan.buttons["articleContents"].tap()
        let communities = taiwan.buttons["逃入内山后的追捕依赖原住民社群，却非所有社群一致协力"]
        XCTAssertTrue(communities.exists); communities.tap()
        XCTAssertTrue(taiwan.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是全岛原住民共同选择")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v159_lsw4", in: taiwan)
        XCTAssertTrue(taiwan.descendants(matching: .any)["source_v159_ntu_taiwan"].waitForExistence(timeout: 3))
        taiwan.swipeUp()
        shot("v159-lin-shuangwen-indigenous-communities", taiwan)
        taiwan.terminate()

        let evidence = XCUIApplication()
        evidence.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        evidence.launch()
        XCTAssertTrue(evidence.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        evidence.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let evidenceSearch = evidence.searchFields.firstMatch
        XCTAssertTrue(evidenceSearch.waitForExistence(timeout: 5)); evidenceSearch.tap(); evidenceSearch.typeText("锡侯")
        let evidenceResult = evidence.buttons["search_person_q159_wangxihou"]
        XCTAssertTrue(evidenceResult.waitForExistence(timeout: 5)); evidenceResult.tap()
        XCTAssertTrue(evidence.buttons["articleEntry"].waitForExistence(timeout: 5)); evidence.buttons["articleEntry"].tap()
        XCTAssertTrue(evidence.buttons["articleContents"].waitForExistence(timeout: 5)); evidence.buttons["articleContents"].tap()
        let procedure = evidence.buttons["地方检举、巡抚审讯与皇帝加重构成层层升级链条"]
        XCTAssertTrue(procedure.exists); procedure.tap()
        XCTAssertTrue(evidence.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "供词是在拘押审讯中形成")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v159_wxh3", in: evidence)
        XCTAssertTrue(evidence.descendants(matching: .any)["source_v159_dpm_text_cases"].waitForExistence(timeout: 3))
        evidence.swipeUp()
        shot("v159-wang-xihou-coerced-evidence", evidence)
    }

    @MainActor func testV160JiaqingSeparatesOfficialLabelsAndMaritimeEvidence() throws {
        let rebellion = XCUIApplication()
        rebellion.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        rebellion.launch()
        XCTAssertTrue(rebellion.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        rebellion.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = rebellion.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("聪儿")
        let result = rebellion.buttons["search_person_q160_wangconger"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(rebellion.buttons["articleEntry"].waitForExistence(timeout: 5)); rebellion.buttons["articleEntry"].tap()
        XCTAssertTrue(rebellion.buttons["articleContents"].waitForExistence(timeout: 5)); rebellion.buttons["articleContents"].tap()
        let nameEvidence = rebellion.buttons["名字本身就是史料问题"]
        XCTAssertTrue(nameEvidence.exists); nameEvidence.tap()
        XCTAssertTrue(rebellion.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "官修传多称她为‘齐王氏’")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(rebellion.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "伪装成档案事实")).firstMatch.exists)
        openChapterSources("v160_wangconger1", in: rebellion)
        XCTAssertTrue(rebellion.descendants(matching: .any)["source_v160_qsg344"].waitForExistence(timeout: 3))
        rebellion.swipeUp()
        shot("v160-wang-conger-name-and-source-boundary", rebellion)
        rebellion.terminate()

        let maritime = XCUIApplication()
        maritime.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        maritime.launch()
        XCTAssertTrue(maritime.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        maritime.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let maritimeSearch = maritime.searchFields.firstMatch
        XCTAssertTrue(maritimeSearch.waitForExistence(timeout: 5)); maritimeSearch.tap(); maritimeSearch.typeText("李长庚")
        let maritimeResult = maritime.buttons["search_person_q160_lichanggeng"]
        XCTAssertTrue(maritimeResult.waitForExistence(timeout: 5)); maritimeResult.tap()
        XCTAssertTrue(maritime.buttons["articleEntry"].waitForExistence(timeout: 5)); maritime.buttons["articleEntry"].tap()
        XCTAssertTrue(maritime.buttons["articleContents"].waitForExistence(timeout: 5)); maritime.buttons["articleContents"].tap()
        let blockade = maritime.buttons["断接济需要理解岸上社会"]
        XCTAssertTrue(blockade.exists); blockade.tap()
        XCTAssertTrue(maritime.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "受胁迫或普通交易")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v160_lichanggeng3", in: maritime)
        XCTAssertTrue(maritime.descendants(matching: .any)["source_v160_qsg359"].waitForExistence(timeout: 3))
        maritime.swipeUp()
        shot("v160-li-changgeng-coastal-society", maritime)
    }

    @MainActor func testV161LateJiaqingShowsInterrogationAndDualDiplomaticArchives() throws {
        let palace = XCUIApplication()
        palace.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        palace.launch()
        XCTAssertTrue(palace.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        palace.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = palace.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("林清")
        let result = palace.buttons["search_person_q161_linqing"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !palace.buttons["articleEntry"].waitForExistence(timeout: 5) { palace.buttons["search_person_q161_linqing"].tap() }
        XCTAssertTrue(palace.buttons["articleEntry"].waitForExistence(timeout: 5)); palace.buttons["articleEntry"].tap()
        XCTAssertTrue(palace.buttons["articleContents"].waitForExistence(timeout: 5)); palace.buttons["articleContents"].tap()
        let interrogation = palace.buttons["被捕与廷讯由胜利者记录"]
        XCTAssertTrue(interrogation.exists); interrogation.tap()
        XCTAssertTrue(palace.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不受审讯环境影响")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(palace.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不应把其中每项归责")).firstMatch.exists)
        openChapterSources("v161_linqing4", in: palace)
        XCTAssertTrue(palace.descendants(matching: .any)["source_v161_qsl275"].waitForExistence(timeout: 3))
        palace.swipeUp()
        shot("v161-lin-qing-interrogation-boundary", palace)
        palace.terminate()

        let embassy = XCUIApplication()
        embassy.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        embassy.launch()
        XCTAssertTrue(embassy.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        embassy.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let embassySearch = embassy.searchFields.firstMatch
        XCTAssertTrue(embassySearch.waitForExistence(timeout: 5)); embassySearch.tap(); embassySearch.typeText("阿美士德")
        let embassyResult = embassy.buttons["search_person_q161_amherst"]
        XCTAssertTrue(embassyResult.waitForExistence(timeout: 5)); Thread.sleep(forTimeInterval: 1); embassyResult.tap()
        if !embassy.buttons["articleEntry"].waitForExistence(timeout: 5) { embassy.buttons["search_person_q161_amherst"].tap() }
        XCTAssertTrue(embassy.buttons["articleEntry"].waitForExistence(timeout: 5)); embassy.buttons["articleEntry"].tap()
        XCTAssertTrue(embassy.buttons["articleContents"].waitForExistence(timeout: 5)); embassy.buttons["articleContents"].tap()
        let archives = embassy.buttons["疲惫、时间压力与沟通共同失灵"]
        XCTAssertTrue(archives.exists); archives.tap()
        XCTAssertTrue(embassy.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "两套记录都服务于本国问责")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v161_amherst3", in: embassy)
        XCTAssertTrue(embassy.descendants(matching: .any)["source_v161_anu_amherst"].waitForExistence(timeout: 3))
        embassy.swipeUp()
        shot("v161-amherst-dual-archives", embassy)
    }

    @MainActor func testV162EarlyDaoguangConnectsSeaTransportAndLaborCosts() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("陶澍")
        let result = app.buttons["search_person_q162_taoshu"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !app.buttons["articleEntry"].waitForExistence(timeout: 5) { app.buttons["search_person_q162_taoshu"].tap() }
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let chapter = app.buttons["海运是被河道逼出的试验"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "把风险转给海员与商人")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v162_taoshu2", in: app)
        XCTAssertTrue(app.descendants(matching: .any)["source_v162_qsg122"].waitForExistence(timeout: 3))
        app.swipeUp()
        shot("v162-taoshu-sea-transport-labor", app)
    }

    @MainActor func testV163DynastyOverviewStartsWithHistoryAndEarlyXianfengKeepsEvidenceBoundaries() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reach(overview.buttons["dynasty_qing"], in: overview, attempts: 14); overview.buttons["dynasty_qing"].tap()
        XCTAssertTrue(overview.staticTexts["朝代总览"].waitForExistence(timeout: 5))
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_qing"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_qing"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_qing"].exists)
        shot("v163-qing-overview-without-duplicate-guide", overview)
        overview.terminate()

        let reading = XCUIApplication()
        reading.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        reading.launch()
        XCTAssertTrue(reading.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reading.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = reading.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("杨秀清")
        let result = reading.buttons["search_person_q163_yangxiuqing"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !reading.buttons["articleEntry"].waitForExistence(timeout: 5) { reading.buttons["search_person_q163_yangxiuqing"].tap() }
        XCTAssertTrue(reading.buttons["articleEntry"].waitForExistence(timeout: 5)); reading.buttons["articleEntry"].tap()
        XCTAssertTrue(reading.buttons["articleContents"].waitForExistence(timeout: 5)); reading.buttons["articleContents"].tap()
        let chapter = reading.buttons["天京中枢扩大了权力差距"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(reading.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能证明平等理想已经落实")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v163_yangxiuqing4", in: reading)
        XCTAssertTrue(reading.descendants(matching: .any)["source_v163_qsg475"].waitForExistence(timeout: 3))
        reading.swipeUp()
        shot("v163-yang-xiuqing-power-and-evidence", reading)
    }

    @MainActor func testV164DynastyOverviewOmitsDuplicateDestinationGuide() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reach(app.buttons["dynasty_qing"], in: app, attempts: 14)
        app.buttons["dynasty_qing"].tap()
        XCTAssertTrue(app.staticTexts["朝代总览"].waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从这里继续"].exists)
        XCTAssertFalse(app.buttons["dynastySequence_qing"].exists)
        XCTAssertFalse(app.buttons["dynastyFamily_qing"].exists)
        XCTAssertFalse(app.buttons["dynastyCollection_qing"].exists)
        shot("v164-qing-overview-without-duplicate-destination-guide", app)
    }

    @MainActor func testV164LateXianfengSeparatesReformProposalFromImplementation() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("洪仁玕")
        let result = app.buttons["search_person_q164_hongrengan"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !app.buttons["articleEntry"].waitForExistence(timeout: 5) { app.buttons["search_person_q164_hongrengan"].tap() }
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let chapter = app.buttons["《资政新篇》是建议书而非成就清单"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不等于建立预算")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v164_hongrengan3", in: app)
        XCTAssertTrue(app.descendants(matching: .any)["source_v164_zizheng"].waitForExistence(timeout: 3))
        app.swipeUp()
        shot("v164-hong-rengan-proposal-and-implementation", app)
    }

    @MainActor func testV165EarlyTongzhiShowsJointRegencyAndDocumentProcedure() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("慈安")
        let result = app.buttons["search_person_q165_cian"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !app.buttons["articleEntry"].waitForExistence(timeout: 5) { app.buttons["search_person_q165_cian"].tap() }
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let chapter = app.buttons["两枚印章把幼帝名义转成审阅程序"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "同道堂")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v165_cian_2", in: app)
        XCTAssertTrue(app.descendants(matching: .any)["source_v165_dpm_curtain"].waitForExistence(timeout: 3))
        app.swipeUp()
        shot("v165-cian-joint-regency-document-procedure", app)
    }

    @MainActor func testV166LateTongzhiSeparatesWeddingArchiveFromPalaceLegend() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("阿鲁特氏")
        let result = app.buttons["search_person_q166_alute"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !app.buttons["articleEntry"].waitForExistence(timeout: 5) { app.buttons["search_person_q166_alute"].tap() }
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let chapter = app.buttons["光绪元年的去世"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "证据层级不同")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v166_alute_4", in: app)
        XCTAssertTrue(app.descendants(matching: .any)["source_v166_dpm_marriage"].waitForExistence(timeout: 3))
        app.swipeUp()
        shot("v166-alute-archive-and-palace-legend", app)
    }

    @MainActor func testV167EarlyGuangxuShowsReliefRegistrationBoundary() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("经元善")
        let result = app.buttons["search_person_q167_jingyuanshan"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !app.buttons["articleEntry"].waitForExistence(timeout: 5) { app.buttons["search_person_q167_jingyuanshan"].tap() }
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let chapter = app.buttons["查户与公平的难题"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "妇女儿童")).firstMatch.waitForExistence(timeout: 5))
        openChapterSources("v167_jingyuanshan_3", in: app)
        XCTAssertTrue(app.descendants(matching: .any)["source_v167_zhejiang_jing"].waitForExistence(timeout: 3))
        app.swipeUp()
        shot("v167-jing-yuanshan-relief-registration-boundary", app)
    }

    @MainActor func testV168TaiwanModernizationKeepsLandAndIndigenousBoundary() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("刘铭传")
        let result = app.buttons["search_person_q165_liumingchuan"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !app.buttons["articleEntry"].waitForExistence(timeout: 5) { app.buttons["search_person_q165_liumingchuan"].tap() }
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let chapter = app.buttons["山地政策的土地边界"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "原住民族土地")).firstMatch.waitForExistence(timeout: 5))
        shot("v168-liu-mingchuan-land-and-indigenous-chapter", app)
        openChapterSources("v168_liumingchuan_5", in: app)
        XCTAssertTrue(app.descendants(matching: .any)["source_v168_taiwan"].waitForExistence(timeout: 3))
        app.swipeUp()
        shot("v168-liu-mingchuan-land-and-indigenous-sources", app)
    }

    @MainActor func testV169OverviewOmitsGuideAndDengShichangSeparatesMemoryFromEvidence() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reach(overview.buttons["dynasty_qing"], in: overview, attempts: 14)
        overview.buttons["dynasty_qing"].tap()
        XCTAssertTrue(overview.staticTexts["朝代总览"].waitForExistence(timeout: 5))
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_qing"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_qing"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_qing"].exists)
        shot("v169-qing-overview-without-text-guide", overview)
        overview.terminate()

        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("邓世昌")
        let result = app.buttons["search_person_q169_dengshichang"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !app.buttons["articleEntry"].waitForExistence(timeout: 5) { app.buttons["search_person_q169_dengshichang"].tap() }
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let chapter = app.buttons["致远冲击与证据边界"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "后世叙述中层累")).firstMatch.waitForExistence(timeout: 5))
        shot("v169-deng-shichang-evidence-boundary", app)
        openChapterSources("v169_dengshichang_3", in: app)
        XCTAssertTrue(app.descendants(matching: .any)["source_v169_qsg460"].waitForExistence(timeout: 3))
        shot("v169-deng-shichang-source-cards", app)
        app.swipeUp()
        shot("v169-deng-shichang-sources", app)
    }

    @MainActor func testV170TanSitongSeparatesActionFromLaterCoupNarrative() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("谭嗣同")
        let result = app.buttons["search_person_q170_tansitong"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !app.buttons["articleEntry"].waitForExistence(timeout: 5) { app.buttons["search_person_q170_tansitong"].tap() }
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let chapter = app.buttons["夜访袁世凯与政变时序"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "告密时间与政变是否已先发动")).firstMatch.waitForExistence(timeout: 5))
        shot("v170-tan-sitong-coup-timeline-boundary", app)
        openChapterSources("v170_tansitong_4", in: app)
        XCTAssertTrue(app.descendants(matching: .any)["source_v170_wuxu_record"].waitForExistence(timeout: 3))
        shot("v170-tan-sitong-source-cards", app)
    }

    @MainActor func testV171YuxianKeepsAntiImperialismSeparateFromCivilianKilling() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons.matching(NSPredicate(format: "identifier == %@", "globalSearch")).firstMatch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("毓贤")
        let result = app.buttons["search_person_q171_yuxian"]
        XCTAssertTrue(result.waitForExistence(timeout: 8)); Thread.sleep(forTimeInterval: 1); result.tap()
        if !app.buttons["articleEntry"].waitForExistence(timeout: 5) { app.buttons["search_person_q171_yuxian"].tap() }
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5)); app.buttons["articleEntry"].tap()
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 5)); app.buttons["articleContents"].tap()
        let chapter = app.buttons["山西杀戮不是失控传闻"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "反对外国教会特权与杀害本地平民是两件事")).firstMatch.waitForExistence(timeout: 5))
        shot("v171-yuxian-civilian-responsibility", app)
        openChapterSources("q171_yuxian-3", in: app)
        XCTAssertTrue(app.descendants(matching: .any)["source_v171_qsg465"].waitForExistence(timeout: 3))
        shot("v171-yuxian-source-cards", app)
        let lastSource = app.descendants(matching: .any)["source_v171_dpm_gengzi"]
        reach(lastSource, in: app, attempts: 8)
        XCTAssertTrue(lastSource.isHittable)
        let lastSourceNote = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "以清宫档案讨论联军入京")).firstMatch
        reach(lastSourceNote, in: app, attempts: 4)
        XCTAssertTrue(lastSourceNote.isHittable)
        var clearanceAttempts = 0
        while lastSourceNote.frame.maxY > app.frame.height - 190, clearanceAttempts < 4 {
            let start = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.72))
            let end = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.58))
            start.press(forDuration: 0.05, thenDragTo: end)
            clearanceAttempts += 1
        }
        XCTAssertLessThanOrEqual(lastSourceNote.frame.maxY, app.frame.height - 190)
        shot("v171-yuxian-source-ending-above-bars", app)
    }

    @MainActor func testV172PrehistoryMapAddsEvidenceBoundedMissingSites() throws {
        let app = launch(enterFamily: false)
        XCTAssertTrue(app.buttons["dynasty_prehistory"].waitForExistence(timeout: 5))
        app.buttons["dynasty_prehistory"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["prehistoryPage"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.descendants(matching: .any)["prehistoryTimeMap"].exists)
        XCTAssertTrue(app.sliders["historyTimeSlider"].exists)
        shot("v172-prehistory-map-first", app)

        let count = app.staticTexts["prehistorySiteCount"]
        reach(count, in: app, attempts: 16)
        XCTAssertEqual(count.label, "29处")
        let baishiya = app.buttons["prehistoricGuide_baishiya"]
        reach(baishiya, in: app, attempts: 16)
        XCTAssertTrue(baishiya.isHittable)
        shot("v172-prehistory-expanded-guide", app)
        baishiya.tap()

        XCTAssertTrue(app.descendants(matching: .any)["prehistorySiteDetail_baishiya"].waitForExistence(timeout: 5))
        for title in ["一件下颌骨怎样获得身份", "从一件化石回到地层", "肋骨补上晚期证据", "高海拔生存不是一句适应", "丹尼索瓦贡献不等于直系族谱"] {
            XCTAssertTrue(app.staticTexts[title].exists, title)
        }
        shot("v172-baishiya-reading-opening", app)
        let finalSection = app.staticTexts["丹尼索瓦贡献不等于直系族谱"]
        reach(finalSection, in: app, attempts: 20)
        XCTAssertTrue(finalSection.isHittable)
        let evidence = app.staticTexts["证据如何解读"]
        reach(evidence, in: app, attempts: 8)
        XCTAssertTrue(evidence.isHittable)
        reach(app.buttons["资料与出处"], in: app, attempts: 8)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable)
        app.buttons["资料与出处"].tap()
        let firstSource = app.buttons["source_v172_itpcas_baishiya2020"]
        XCTAssertTrue(firstSource.waitForExistence(timeout: 5))
        XCTAssertTrue(app.buttons["source_v172_itpcas_baishiya2024"].exists)
        reach(firstSource, in: app, attempts: 6)
        XCTAssertTrue(firstSource.isHittable)
        shot("v172-baishiya-evidence-and-sources", app)
    }

    @MainActor func testV173XiaOverviewOmitsDuplicateGuideAndObjectsReadInLayers() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "xia"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertTrue(overview.buttons["dynasty_xia"].waitForExistence(timeout: 5))
        overview.buttons["dynasty_xia"].tap()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyDetail_xia"].waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_xia"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_xia"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_xia"].exists)
        shot("v173-xia-overview-without-duplicate-guide", overview)
        overview.terminate()

        let collection = XCUIApplication()
        collection.launchArguments = ["--uitesting", "--ui-dynasty", "xia"]
        collection.launch()
        XCTAssertTrue(collection.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        collection.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["collectionPage_xia"].waitForExistence(timeout: 5))
        collection.buttons["collectionCategory_architecture"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["collectionCategoryPage_architecture"].waitForExistence(timeout: 5))
        let erlitou = collection.buttons["artifact_v59_obj_erlitou_site"]
        XCTAssertTrue(erlitou.waitForExistence(timeout: 5)); erlitou.tap()
        XCTAssertTrue(collection.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是一件孤立文物")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(collection.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "影响、交换与直接统治不是同一个概念")).firstMatch.exists)
        shot("v173-erlitou-layered-reading-opening", collection)
        reach(collection.buttons["资料与出处"], in: collection, attempts: 18)
        XCTAssertTrue(collection.buttons["资料与出处"].isHittable); collection.buttons["资料与出处"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["source_v59_ndrc_erlitou"].waitForExistence(timeout: 5))
        XCTAssertTrue(collection.descendants(matching: .any)["source_v59_nmc_ancient_state"].exists)
        let finalSource = collection.descendants(matching: .any)["source_v59_oxford_xia"]
        reach(finalSource, in: collection, attempts: 8)
        for _ in 0..<3 { collection.swipeUp() }
        XCTAssertTrue(finalSource.isHittable)
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, collection.tabBars.firstMatch.frame.minY - 16)
        shot("v173-erlitou-sources-and-page-ending", collection)
    }

    @MainActor func testV174ShangOverviewAndMaterialHistoryKeepEvidenceLayers() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "shang"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertTrue(overview.buttons["dynasty_shang"].waitForExistence(timeout: 5))
        overview.buttons["dynasty_shang"].tap()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyDetail_shang"].waitForExistence(timeout: 5))
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_shang"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_shang"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_shang"].exists)
        shot("v174-shang-overview-without-duplicate-guide", overview)
        overview.terminate()

        let collection = XCUIApplication()
        collection.launchArguments = ["--uitesting", "--ui-dynasty", "shang"]
        collection.launch()
        XCTAssertTrue(collection.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        collection.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["collectionPage_shang"].waitForExistence(timeout: 5))
        collection.buttons["collectionCategory_architecture"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["collectionCategoryPage_architecture"].waitForExistence(timeout: 5))
        let yinxu = collection.buttons["artifact_v57_obj_yinxu"]
        XCTAssertTrue(yinxu.waitForExistence(timeout: 5)); yinxu.tap()
        XCTAssertTrue(collection.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是一座被城墙整齐圈住的单一宫城")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(collection.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "王室文字最清楚，不等于王室就是社会全部")).firstMatch.exists)
        shot("v174-yinxu-city-and-evidence-layers", collection)
        reach(collection.buttons["资料与出处"], in: collection, attempts: 18)
        XCTAssertTrue(collection.buttons["资料与出处"].isHittable); collection.buttons["资料与出处"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["source_v174_neac_yinxu"].waitForExistence(timeout: 5))
        let finalSource = collection.descendants(matching: .any)["source_v57_ndrc"]
        reach(finalSource, in: collection, attempts: 8)
        for _ in 0..<3 { collection.swipeUp() }
        XCTAssertTrue(finalSource.isHittable)
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, collection.tabBars.firstMatch.frame.minY - 16)
        shot("v174-yinxu-sources-and-page-ending", collection)
    }

    @MainActor func testV175ZhouOverviewAndHeZunKeepAncientChinaMeaningBounded() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "zhou"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertTrue(overview.buttons["dynasty_zhou"].waitForExistence(timeout: 5))
        overview.buttons["dynasty_zhou"].tap()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyDetail_zhou"].waitForExistence(timeout: 5))
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_zhou"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_zhou"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_zhou"].exists)
        shot("v175-zhou-overview-without-duplicate-guide", overview)
        overview.terminate()

        let collection = XCUIApplication()
        collection.launchArguments = ["--uitesting", "--ui-dynasty", "zhou"]
        collection.launch()
        XCTAssertTrue(collection.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        collection.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["collectionPage_zhou"].waitForExistence(timeout: 5))
        collection.buttons["collectionCategory_objects"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["collectionCategoryPage_objects"].waitForExistence(timeout: 5))
        let heZun = collection.buttons["artifact_v58_obj_hezun"]
        XCTAssertTrue(heZun.waitForExistence(timeout: 5)); heZun.tap()
        XCTAssertTrue(collection.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "12行122字铭文")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(collection.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能直接等同现代国家名称")).firstMatch.exists)
        shot("v175-he-zun-ancient-china-evidence-boundary", collection)
        reach(collection.buttons["资料与出处"], in: collection, attempts: 18)
        XCTAssertTrue(collection.buttons["资料与出处"].isHittable); collection.buttons["资料与出处"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["source_v175_saac_hezun"].waitForExistence(timeout: 5))
        let finalSource = collection.descendants(matching: .any)["source_v58_topic_duke_zhou_1"]
        reach(finalSource, in: collection, attempts: 8)
        for _ in 0..<3 { collection.swipeUp() }
        XCTAssertTrue(finalSource.isHittable)
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, collection.tabBars.firstMatch.frame.minY - 16)
        shot("v175-he-zun-sources-and-page-ending", collection)
    }

    @MainActor func testV176GuodianKeepsManuscriptOrderAndTextualClaimsBounded() throws {
        let collection = XCUIApplication()
        collection.launchArguments = ["--uitesting", "--ui-dynasty", "zhou"]
        collection.launch()
        XCTAssertTrue(collection.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        collection.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["collectionPage_zhou"].waitForExistence(timeout: 5))
        collection.buttons["collectionCategory_texts"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["collectionCategoryPage_texts"].waitForExistence(timeout: 5))
        let guodian = collection.buttons["artifact_v58_obj_guodian"]
        XCTAssertTrue(guodian.waitForExistence(timeout: 5)); guodian.tap()
        XCTAssertTrue(collection.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "1993年")).firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(collection.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能据此宣布传世《老子》为伪书")).firstMatch.exists)
        shot("v176-guodian-manuscript-order-and-text-boundary", collection)
        reach(collection.buttons["资料与出处"], in: collection, attempts: 20)
        XCTAssertTrue(collection.buttons["资料与出处"].isHittable); collection.buttons["资料与出处"].tap()
        XCTAssertTrue(collection.descendants(matching: .any)["source_v176_hubei_guodian"].waitForExistence(timeout: 5))
        let finalSource = collection.descendants(matching: .any)["source_v58_topic_laozi_1"]
        reach(finalSource, in: collection, attempts: 8)
        for _ in 0..<3 { collection.swipeUp() }
        XCTAssertTrue(finalSource.isHittable)
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, collection.tabBars.firstMatch.frame.minY - 16)
        shot("v176-guodian-sources-and-page-ending", collection)
    }

    @MainActor func testV177RepublicTopicSeparatesChronologyFromModernRepublic() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_zhou"], in: app, attempts: 8); app.buttons["dynasty_zhou"].tap()
        reach(app.buttons["zhouGuideEntry"], in: app, attempts: 12); app.buttons["zhouGuideEntry"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["zhouGuidePage"].waitForExistence(timeout: 5))
        let topic = app.buttons["zhouTopic_liwang-republic"]
        reach(topic, in: app, attempts: 8); XCTAssertTrue(topic.isHittable); topic.tap()
        XCTAssertTrue(app.descendants(matching: .any)["eraTopic_liwang-republic"].waitForExistence(timeout: 5))
        let citizenBoundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "拥有同等政治权利的全国公民")).firstMatch
        reach(citizenBoundary, in: app, attempts: 4)
        XCTAssertTrue(citizenBoundary.exists)
        let evidenceBoundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能把争议包装成已经找到唯一“历史真相”")).firstMatch
        reach(evidenceBoundary, in: app, attempts: 5)
        XCTAssertTrue(evidenceBoundary.exists)
        shot("v177-republic-chronology-and-power-crisis", app)
        let finalSource = app.staticTexts["zhouSourceKind_2"]
        reach(finalSource, in: app, attempts: 20)
        XCTAssertTrue(finalSource.label.contains("古籍转录"))
        for _ in 0..<3 { app.swipeUp() }
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, app.tabBars.firstMatch.frame.minY - 16)
        shot("v177-republic-three-sources-and-page-ending", app)
    }

    @MainActor func testV178MohismSeparatesEthicsGovernanceAndTextLayers() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_zhou"], in: app, attempts: 8); app.buttons["dynasty_zhou"].tap()
        reach(app.buttons["zhouGuideEntry"], in: app, attempts: 12); app.buttons["zhouGuideEntry"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["zhouGuidePage"].waitForExistence(timeout: 5))
        app.buttons["zhouPeriod_战国"].tap()
        let topic = app.buttons["zhouTopic_mozi"]
        reach(topic, in: app, attempts: 8); XCTAssertTrue(topic.isHittable); topic.tap()
        XCTAssertTrue(app.descendants(matching: .any)["eraTopic_mozi"].waitForExistence(timeout: 5))
        let governanceBoundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能直接改写成现代平等或民主理论")).firstMatch
        reach(governanceBoundary, in: app, attempts: 5)
        XCTAssertTrue(governanceBoundary.exists)
        let textBoundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能把古代概念直接换成现代学科教材")).firstMatch
        reach(textBoundary, in: app, attempts: 6)
        XCTAssertTrue(textBoundary.exists)
        shot("v178-mozi-ethics-governance-and-text-layers", app)
        let finalSource = app.staticTexts["zhouSourceKind_2"]
        reach(finalSource, in: app, attempts: 18)
        XCTAssertEqual(finalSource.label, "古籍转录　ctext.org")
        for _ in 0..<3 { app.swipeUp() }
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, app.tabBars.firstMatch.frame.minY - 16)
        shot("v178-mozi-sources-and-page-ending", app)
    }

    @MainActor func testV179KingWulingConnectsReformWarAndSuccession() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_zhou"], in: app, attempts: 8); app.buttons["dynasty_zhou"].tap()
        reach(app.buttons["zhouGuideEntry"], in: app, attempts: 12); app.buttons["zhouGuideEntry"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["zhouGuidePage"].waitForExistence(timeout: 5))
        app.buttons["zhouPeriod_战国"].tap()
        let topic = app.buttons["zhouTopic_zhao-wuling"]
        reach(topic, in: app, attempts: 8); XCTAssertTrue(topic.isHittable); topic.tap()
        XCTAssertTrue(app.descendants(matching: .any)["eraTopic_zhao-wuling"].waitForExistence(timeout: 5))
        let sourceBoundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能视为前307年的会议录音")).firstMatch
        reach(sourceBoundary, in: app, attempts: 5)
        XCTAssertTrue(sourceBoundary.exists)
        let successionBoundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "军事改革与稳定继承是两种不同能力")).firstMatch
        reach(successionBoundary, in: app, attempts: 7)
        XCTAssertTrue(successionBoundary.exists)
        shot("v179-wuling-reform-war-and-succession", app)
        let finalSource = app.staticTexts["zhouSourceKind_2"]
        reach(finalSource, in: app, attempts: 18)
        XCTAssertEqual(finalSource.label, "古籍转录　ctext.org")
        for _ in 0..<3 { app.swipeUp() }
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, app.tabBars.firstMatch.frame.minY - 16)
        shot("v179-wuling-sources-and-page-ending", app)
    }

    @MainActor func testV180DujiangyanSeparatesFoundationFromContinuousMaintenance() throws {
        let app = launch(enterFamily: false)
        reach(app.buttons["dynasty_zhou"], in: app, attempts: 8); app.buttons["dynasty_zhou"].tap()
        reach(app.buttons["zhouGuideEntry"], in: app, attempts: 12); app.buttons["zhouGuideEntry"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["zhouGuidePage"].waitForExistence(timeout: 5))
        app.buttons["zhouPeriod_战国"].tap()
        let topic = app.buttons["zhouTopic_li-bing-dujiangyan"]
        reach(topic, in: app, attempts: 10); XCTAssertTrue(topic.isHittable); topic.tap()
        XCTAssertTrue(app.descendants(matching: .any)["eraTopic_li-bing-dujiangyan"].waitForExistence(timeout: 5))
        let datingBoundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "通行框架而非考古测年到年的结论")).firstMatch
        reach(datingBoundary, in: app, attempts: 5)
        XCTAssertTrue(datingBoundary.exists)
        let maintenanceBoundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是战国竹笼原封不动保存至今")).firstMatch
        reach(maintenanceBoundary, in: app, attempts: 8)
        XCTAssertTrue(maintenanceBoundary.exists)
        shot("v180-dujiangyan-foundation-and-continuous-maintenance", app)
        let finalSource = app.staticTexts["zhouSourceKind_2"]
        reach(finalSource, in: app, attempts: 18)
        XCTAssertEqual(finalSource.label, "古籍转录　ctext.org")
        for _ in 0..<3 { app.swipeUp() }
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, app.tabBars.firstMatch.frame.minY - 16)
        shot("v180-dujiangyan-sources-and-page-ending", app)
    }

    @MainActor func testV181ShuihudiSeparatesLegalTextsFromLocalPractice() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qin"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reach(app.buttons["dynasty_qin"], in: app, attempts: 12)
        XCTAssertTrue(app.buttons["dynasty_qin"].isHittable); app.buttons["dynasty_qin"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyDetail_qin"].waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从这里继续"].exists)
        XCTAssertEqual(app.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        shot("v181-qin-overview-without-duplicate-guide", app)

        app.tabBars.buttons["遗珍"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["collectionPage_qin"].waitForExistence(timeout: 5))
        app.buttons["collectionCategory_texts"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["collectionCategoryPage_texts"].waitForExistence(timeout: 5))
        let slips = app.buttons["artifact_v48q_shuihudi"]
        XCTAssertTrue(slips.waitForExistence(timeout: 5)); slips.tap()
        let excavation = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "一千一百五十五枚竹简")).firstMatch
        XCTAssertTrue(excavation.waitForExistence(timeout: 5))
        shot("v181-shuihudi-text-types-and-official-practice", app)

        let boundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能把整批简都笼统称为“秦法典”")).firstMatch
        reach(boundary, in: app, attempts: 16)
        XCTAssertTrue(boundary.exists)
        reach(app.buttons["资料与出处"], in: app, attempts: 8)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable); app.buttons["资料与出处"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["source_v48q_hubei_slips"].waitForExistence(timeout: 5))
        let finalSource = app.descendants(matching: .any)["source_v181_hubei_slips_catalog"]
        reach(finalSource, in: app, attempts: 8)
        for _ in 0..<3 { app.swipeUp() }
        XCTAssertTrue(finalSource.isHittable)
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, app.tabBars.firstMatch.frame.minY - 16)
        shot("v181-shuihudi-sources-and-page-ending", app)
    }

    @MainActor func testV182DazexiangSeparatesMobilizingNarrativeFromQinLaw() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qin"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["successionPage_qin"].waitForExistence(timeout: 5))
        app.buttons["succession_qin_0"].tap()
        XCTAssertTrue(app.buttons["personHero"].waitForExistence(timeout: 5)); app.buttons["personHero"].tap()
        reach(app.buttons["eventCategory_社会"], in: app, attempts: 12)
        app.buttons["eventCategory_社会"].tap()
        reach(app.buttons["category_events"], in: app, attempts: 12)
        app.buttons["category_events"].tap()

        let uprising = app.buttons["event_v48q_dazexiang"]
        reach(uprising, in: app, attempts: 10)
        XCTAssertTrue(uprising.isHittable); uprising.tap()
        XCTAssertTrue(app.staticTexts["发生了什么"].waitForExistence(timeout: 5))
        let lawBoundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能直接当作秦法通则")).firstMatch
        reach(lawBoundary, in: app, attempts: 10)
        XCTAssertTrue(lawBoundary.exists)
        let broaderCause = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "秦亡还涉及二世政治")).firstMatch
        reach(broaderCause, in: app, attempts: 6)
        XCTAssertTrue(broaderCause.exists)
        shot("v182-dazexiang-mobilization-law-and-broader-causes", app)

        reach(app.buttons["资料与出处"], in: app, attempts: 8)
        XCTAssertTrue(app.buttons["资料与出处"].isHittable); app.buttons["资料与出处"].tap()
        XCTAssertTrue(app.descendants(matching: .any)["source_v48q_shiji48"].waitForExistence(timeout: 5))
        let finalSource = app.descendants(matching: .any)["source_v48q_hubei_slips"]
        reach(finalSource, in: app, attempts: 8)
        for _ in 0..<3 { app.swipeUp() }
        XCTAssertTrue(finalSource.isHittable)
        XCTAssertLessThanOrEqual(finalSource.frame.maxY, app.tabBars.firstMatch.frame.minY - 16)
        shot("v182-dazexiang-sources-and-page-ending", app)
    }

    @MainActor func testV183QinCommandersAndZhaoTuoHaveEvidenceBoundedReadings() throws {
        let commander = XCUIApplication()
        commander.launchArguments = ["--uitesting", "--ui-dynasty", "qin"]
        commander.launch()
        XCTAssertTrue(commander.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        commander.buttons["globalSearch"].tap()
        let commanderSearch = commander.searchFields.firstMatch
        XCTAssertTrue(commanderSearch.waitForExistence(timeout: 5)); commanderSearch.tap(); commanderSearch.typeText("王贲")
        let wangBen = commander.buttons["search_person_qin_wangben"]
        XCTAssertTrue(wangBen.waitForExistence(timeout: 5)); wangBen.tap()
        XCTAssertTrue(commander.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: commander)
        commander.buttons["articleContents"].tap()
        XCTAssertTrue(commander.buttons["引河灌大梁"].exists)
        commander.buttons["引河灌大梁"].tap()
        let waterBoundary = commander.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能据短短几句还原精确渠道")).firstMatch
        XCTAssertTrue(waterBoundary.waitForExistence(timeout: 5))
        shot("v183-wang-ben-water-attack-and-civilian-boundary", commander)
        reach(commander.buttons["资料与出处"], in: commander, attempts: 18)
        XCTAssertTrue(commander.buttons["资料与出处"].isHittable)
        shot("v183-wang-ben-reading-ending", commander)
        commander.terminate()

        let lingnan = XCUIApplication()
        lingnan.launchArguments = ["--uitesting", "--ui-dynasty", "qin"]
        lingnan.launch()
        XCTAssertTrue(lingnan.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        lingnan.buttons["globalSearch"].tap()
        let lingnanSearch = lingnan.searchFields.firstMatch
        XCTAssertTrue(lingnanSearch.waitForExistence(timeout: 5)); lingnanSearch.tap(); lingnanSearch.typeText("赵佗")
        let zhaoTuo = lingnan.buttons["search_person_qin_zhaotuo"]
        XCTAssertTrue(zhaoTuo.waitForExistence(timeout: 5))
        reach(zhaoTuo, in: lingnan, attempts: 6)
        XCTAssertTrue(zhaoTuo.isHittable); zhaoTuo.tap()
        XCTAssertTrue(lingnan.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: lingnan)
        lingnan.buttons["articleContents"].tap()
        XCTAssertTrue(lingnan.buttons["岭南不是等待开发的空地"].exists)
        lingnan.buttons["岭南不是等待开发的空地"].tap()
        let localSociety = lingnan.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能用单向“教化开发”概括")).firstMatch
        XCTAssertTrue(localSociety.waitForExistence(timeout: 5))
        shot("v183-zhao-tuo-lingnan-local-society-boundary", lingnan)
        reach(lingnan.buttons["资料与出处"], in: lingnan, attempts: 18)
        XCTAssertTrue(lingnan.buttons["资料与出处"].isHittable); lingnan.buttons["资料与出处"].tap()
        let museum = lingnan.descendants(matching: .any)["source_v183_nanyue_zhaotuo"]
        reach(museum, in: lingnan, attempts: 10)
        for _ in 0..<3 { lingnan.swipeUp() }
        XCTAssertTrue(museum.exists)
        XCTAssertLessThanOrEqual(museum.frame.maxY, lingnan.buttons["narrationToggle"].frame.minY - 16)
        shot("v183-zhao-tuo-sources-and-page-ending", lingnan)
    }

    @MainActor func testV184DynastyOverviewAndEarlyHanCoalition() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reach(overview.buttons["dynasty_han"], in: overview, attempts: 12)
        XCTAssertTrue(overview.buttons["dynasty_han"].isHittable); overview.buttons["dynasty_han"].tap()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyDetail_han"].waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_han"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_han"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_han"].exists)
        XCTAssertEqual(overview.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        shot("v184-han-overview-without-duplicate-guide", overview)
        overview.terminate()

        let reading = XCUIApplication()
        reading.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        reading.launch()
        XCTAssertTrue(reading.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reading.buttons["globalSearch"].tap()
        let search = reading.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("曹参")
        let result = reading.buttons["search_person_han_caoshen"]
        XCTAssertTrue(result.waitForExistence(timeout: 5)); result.tap()
        XCTAssertTrue(reading.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: reading)
        reading.buttons["articleContents"].tap()
        XCTAssertTrue(reading.buttons["相齐不是入朝前的空白"].exists)
        reading.buttons["相齐不是入朝前的空白"].tap()
        let stateAdministration = reading.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "诸侯国不只是皇子的封地")).firstMatch
        XCTAssertTrue(stateAdministration.waitForExistence(timeout: 5))
        shot("v184-cao-shen-qi-administration", reading)
        reach(reading.buttons["资料与出处"], in: reading, attempts: 18)
        XCTAssertTrue(reading.buttons["资料与出处"].isHittable); reading.buttons["资料与出处"].tap()
        let source = reading.descendants(matching: .any)["source_v158_shiji54"]
        reach(source, in: reading, attempts: 8)
        for _ in 0..<3 { reading.swipeUp() }
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, reading.buttons["narrationToggle"].frame.minY - 16)
        shot("v184-cao-shen-sources-and-page-ending", reading)
    }

    @MainActor func testV185WenJingKingdomFinanceAndEarlyWuCourt() throws {
        let kingdom = XCUIApplication()
        kingdom.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        kingdom.launch()
        XCTAssertTrue(kingdom.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        kingdom.buttons["globalSearch"].tap()
        let kingdomSearch = kingdom.searchFields.firstMatch
        XCTAssertTrue(kingdomSearch.waitForExistence(timeout: 5)); kingdomSearch.tap(); kingdomSearch.typeText("刘濞")
        let liuPi = kingdom.buttons["search_person_han_liupi"]
        XCTAssertTrue(liuPi.waitForExistence(timeout: 5)); liuPi.tap()
        XCTAssertTrue(kingdom.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: kingdom)
        kingdom.buttons["articleContents"].tap()
        XCTAssertTrue(kingdom.buttons["铜山、海盐和轻赋从哪里来"].exists)
        kingdom.buttons["铜山、海盐和轻赋从哪里来"].tap()
        let laborBoundary = kingdom.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能推出居民没有劳役")).firstMatch
        XCTAssertTrue(laborBoundary.waitForExistence(timeout: 5))
        shot("v185-liu-pi-copper-salt-labor-boundary", kingdom)
        reach(kingdom.buttons["资料与出处"], in: kingdom, attempts: 18)
        XCTAssertTrue(kingdom.buttons["资料与出处"].isHittable); kingdom.buttons["资料与出处"].tap()
        XCTAssertTrue(kingdom.descendants(matching: .any)["source_v185_shiji106"].waitForExistence(timeout: 5))
        shot("v185-liu-pi-sources", kingdom)
        kingdom.terminate()

        let court = XCUIApplication()
        court.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        court.launch()
        XCTAssertTrue(court.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        court.buttons["globalSearch"].tap()
        let courtSearch = court.searchFields.firstMatch
        XCTAssertTrue(courtSearch.waitForExistence(timeout: 5)); courtSearch.tap(); courtSearch.typeText("窦太后")
        let dou = court.buttons["search_person_han_doutaihou"]
        XCTAssertTrue(dou.waitForExistence(timeout: 5)); dou.tap()
        XCTAssertTrue(court.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: court)
        court.buttons["articleContents"].tap()
        XCTAssertTrue(court.buttons["建元新政为何遇到东宫"].exists)
        court.buttons["建元新政为何遇到东宫"].tap()
        let courtBoundary = court.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能把这次冲突只写成学派之争")).firstMatch
        XCTAssertTrue(courtBoundary.waitForExistence(timeout: 5))
        shot("v185-dou-court-power-and-thought-boundary", court)
    }

    @MainActor func testV186MiddleLateWuMilitaryCourtRecruitmentAndDiplomacy() throws {
        let frontier = XCUIApplication()
        frontier.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        frontier.launch()
        XCTAssertTrue(frontier.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        frontier.buttons["globalSearch"].tap()
        let frontierSearch = frontier.searchFields.firstMatch
        XCTAssertTrue(frontierSearch.waitForExistence(timeout: 5)); frontierSearch.tap(); frontierSearch.typeText("李广")
        let liGuang = frontier.buttons["search_person_han_liguang"]
        XCTAssertTrue(liGuang.waitForExistence(timeout: 5)); liGuang.tap()
        XCTAssertTrue(frontier.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: frontier)
        frontier.buttons["articleContents"].tap()
        let lostRoad = frontier.buttons["漠北失道不是一句‘命不好’"]
        XCTAssertTrue(lostRoad.exists); lostRoad.tap()
        let commandBoundary = frontier.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能只以‘数奇’或私人排挤解释")).firstMatch
        XCTAssertTrue(commandBoundary.waitForExistence(timeout: 5))
        shot("v186-li-guang-command-and-accountability", frontier)
        reach(frontier.buttons["资料与出处"], in: frontier, attempts: 18)
        XCTAssertTrue(frontier.buttons["资料与出处"].isHittable); frontier.buttons["资料与出处"].tap()
        let source = frontier.descendants(matching: .any)["source_v186_shiji109"]
        reach(source, in: frontier, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, frontier.buttons["narrationToggle"].frame.minY - 16)
        shot("v186-li-guang-sources-and-safe-ending", frontier)
        frontier.terminate()

        let court = XCUIApplication()
        court.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        court.launch()
        XCTAssertTrue(court.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        court.buttons["globalSearch"].tap()
        let courtSearch = court.searchFields.firstMatch
        XCTAssertTrue(courtSearch.waitForExistence(timeout: 5)); courtSearch.tap(); courtSearch.typeText("卫子夫")
        let empress = court.buttons["search_person_han_weizifu"]
        XCTAssertTrue(empress.waitForExistence(timeout: 5)); empress.tap()
        XCTAssertTrue(court.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: court)
        court.buttons["articleContents"].tap()
        let silence = court.buttons["三十八年为何只剩几个节点"]
        XCTAssertTrue(silence.exists); silence.tap()
        let evidenceBoundary = court.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能允许我们凭想象补足")).firstMatch
        XCTAssertTrue(evidenceBoundary.waitForExistence(timeout: 5))
        shot("v186-empress-wei-record-silence", court)
    }

    @MainActor func testV187ZhaoXuanDepositionTuntianAndHaihunEvidence() throws {
        let person = XCUIApplication()
        person.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        person.launch()
        XCTAssertTrue(person.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        person.buttons["globalSearch"].tap()
        let search = person.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("刘贺")
        let liuHe = person.buttons["search_person_han_liuhe"]
        XCTAssertTrue(liuHe.waitForExistence(timeout: 5)); liuHe.tap()
        XCTAssertTrue(person.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: person)
        person.buttons["articleContents"].tap()
        let deposition = person.buttons["二十七日记录来自废立文书"]
        XCTAssertTrue(deposition.exists); deposition.tap()
        let documentBoundary = person.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是每天由中立观察者形成的流水账")).firstMatch
        XCTAssertTrue(documentBoundary.waitForExistence(timeout: 5))
        shot("v187-liu-he-deposition-document-boundary", person)
        reach(person.buttons["资料与出处"], in: person, attempts: 18)
        XCTAssertTrue(person.buttons["资料与出处"].isHittable); person.buttons["资料与出处"].tap()
        let source = person.descendants(matching: .any)["source_v187_hanshu63"]
        reach(source, in: person, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, person.buttons["narrationToggle"].frame.minY - 16)
        shot("v187-liu-he-sources-and-safe-ending", person)
        person.terminate()

        let heritage = XCUIApplication()
        heritage.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        heritage.launch()
        XCTAssertTrue(heritage.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        heritage.buttons["globalSearch"].tap()
        let heritageSearch = heritage.searchFields.firstMatch
        XCTAssertTrue(heritageSearch.waitForExistence(timeout: 5)); heritageSearch.tap(); heritageSearch.typeText("墓园")
        let object = heritage.buttons["search_object_v187_haihun_cemetery"]
        XCTAssertTrue(object.waitForExistence(timeout: 5)); object.tap()
        let evidence = heritage.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "墓葬证据与《汉书》废立叙事回答的是不同问题")).firstMatch
        reach(evidence, in: heritage, attempts: 10)
        XCTAssertTrue(evidence.exists)
        shot("v187-haihun-archaeology-and-text-boundary", heritage)
    }

    @MainActor func testV188LateWesternHanKnowledgeFavorAndEvidenceBoundaries() throws {
        let knowledge = XCUIApplication()
        knowledge.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        knowledge.launch()
        XCTAssertTrue(knowledge.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        knowledge.buttons["globalSearch"].tap()
        let knowledgeSearch = knowledge.searchFields.firstMatch
        XCTAssertTrue(knowledgeSearch.waitForExistence(timeout: 5)); knowledgeSearch.tap(); knowledgeSearch.typeText("刘向")
        let liuXiang = knowledge.buttons["search_person_han_liuxiang"]
        XCTAssertTrue(liuXiang.waitForExistence(timeout: 5)); liuXiang.tap()
        XCTAssertTrue(knowledge.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: knowledge)
        knowledge.buttons["articleContents"].tap()
        let collation = knowledge.buttons["中秘书校书不是独自著书"]
        XCTAssertTrue(collation.exists); collation.tap()
        let collaborationBoundary = knowledge.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能把全部典籍都署成刘向个人作品")).firstMatch
        XCTAssertTrue(collaborationBoundary.waitForExistence(timeout: 5))
        shot("v188-liu-xiang-library-collation-boundary", knowledge)
        reach(knowledge.buttons["资料与出处"], in: knowledge, attempts: 18)
        XCTAssertTrue(knowledge.buttons["资料与出处"].isHittable); knowledge.buttons["资料与出处"].tap()
        let source = knowledge.descendants(matching: .any)["source_v188_hanshu36"]
        reach(source, in: knowledge, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, knowledge.buttons["narrationToggle"].frame.minY - 16)
        shot("v188-liu-xiang-sources-and-safe-ending", knowledge)
        knowledge.terminate()

        let favor = XCUIApplication()
        favor.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        favor.launch()
        XCTAssertTrue(favor.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        favor.buttons["globalSearch"].tap()
        let favorSearch = favor.searchFields.firstMatch
        XCTAssertTrue(favorSearch.waitForExistence(timeout: 5)); favorSearch.tap(); favorSearch.typeText("董贤")
        let dongXian = favor.buttons["search_person_han_dongxian"]
        XCTAssertTrue(dongXian.waitForExistence(timeout: 5)); dongXian.tap()
        XCTAssertTrue(favor.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: favor)
        favor.buttons["articleContents"].tap()
        let privateRelation = favor.buttons["断袖不能替代制度分析"]
        XCTAssertTrue(privateRelation.exists); privateRelation.tap()
        let privateBoundary = favor.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能单独证明两人全部私人生活")).firstMatch
        XCTAssertTrue(privateBoundary.waitForExistence(timeout: 5))
        XCTAssertFalse(favor.staticTexts["从这里继续"].exists)
        shot("v188-dong-xian-private-favor-and-public-power", favor)
    }

    @MainActor func testV189XinTransitionAndOverviewUsesOnlyFixedDestinations() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reach(overview.buttons["dynasty_han"], in: overview, attempts: 14)
        overview.buttons["dynasty_han"].tap()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyDetail_han"].waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_han"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_han"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_han"].exists)
        XCTAssertEqual(overview.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        shot("v189-han-overview-without-duplicate-guide", overview)
        overview.terminate()

        let reading = XCUIApplication()
        reading.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        reading.launch()
        XCTAssertTrue(reading.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reading.buttons["globalSearch"].tap()
        let search = reading.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("王莽")
        let wangMang = reading.buttons["search_person_han_wangmang"]
        XCTAssertTrue(wangMang.waitForExistence(timeout: 5)); wangMang.tap()
        XCTAssertTrue(reading.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: reading)
        reading.buttons["articleContents"].tap()
        let reform = reading.buttons["王田、私属与反复币制"]
        XCTAssertTrue(reform.exists); reform.tap()
        let boundary = reading.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "难以形成稳定预期")).firstMatch
        XCTAssertTrue(boundary.waitForExistence(timeout: 5))
        shot("v189-wang-mang-reform-and-execution-cost", reading)
        reach(reading.buttons["资料与出处"], in: reading, attempts: 18)
        reading.buttons["资料与出处"].tap()
        let source = reading.descendants(matching: .any)["source_v189_hanshu99b"]
        reach(source, in: reading, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, reading.buttons["narrationToggle"].frame.minY - 16)
        shot("v189-wang-mang-primary-sources-and-safe-ending", reading)
    }

    @MainActor func testV190EasternHanFoundingNetworksAndEvidenceBoundaries() throws {
        let reading = XCUIApplication()
        reading.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        reading.launch()
        XCTAssertTrue(reading.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(reading.staticTexts["从这里继续"].exists)
        reading.buttons["globalSearch"].tap()
        let search = reading.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("冯异")
        let fengYi = reading.buttons["search_person_han_fengyi"]
        XCTAssertTrue(fengYi.waitForExistence(timeout: 5)); fengYi.tap()
        XCTAssertTrue(reading.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: reading)
        reading.buttons["articleContents"].tap()
        let guanzhong = reading.buttons["关中失败、崤底反击与赤眉投降"]
        XCTAssertTrue(guanzhong.exists); guanzhong.tap()
        let countBoundary = reading.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能视作经过清点的兵员与伤亡统计")).firstMatch
        XCTAssertTrue(countBoundary.waitForExistence(timeout: 5))
        shot("v190-feng-yi-guanzhong-logistics-and-evidence", reading)
        reach(reading.buttons["资料与出处"], in: reading, attempts: 18)
        XCTAssertTrue(reading.buttons["资料与出处"].isHittable); reading.buttons["资料与出处"].tap()
        let source = reading.descendants(matching: .any)["source_v190_houhanshu17"]
        reach(source, in: reading, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, reading.buttons["narrationToggle"].frame.minY - 16)
        shot("v190-feng-yi-primary-source-and-safe-ending", reading)
    }

    @MainActor func testV191MingZhangCourtCaseAndWesternRegionsEvidence() throws {
        let reading = XCUIApplication()
        reading.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        reading.launch()
        XCTAssertTrue(reading.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(reading.staticTexts["从这里继续"].exists)
        reading.buttons["globalSearch"].tap()
        let search = reading.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("刘英")
        let chuKing = reading.buttons["search_person_han_chuwang_ying"]
        XCTAssertTrue(chuKing.waitForExistence(timeout: 5)); chuKing.tap()
        XCTAssertTrue(reading.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: reading)
        reading.buttons["articleContents"].tap()
        let caseAfterDeath = reading.buttons["宗王死后，审讯为何没有停止"]
        XCTAssertTrue(caseAfterDeath.exists); caseAfterDeath.tap()
        let caseBoundary = reading.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能当作已经清点无误的名单")).firstMatch
        XCTAssertTrue(caseBoundary.waitForExistence(timeout: 5))
        shot("v191-chu-king-case-expansion-and-evidence", reading)
        openChapterSources("han_chuwang_ying_4", in: reading)
        let source = reading.descendants(matching: .any)["source_v191_houhanshu42"]
        reach(source, in: reading, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, reading.buttons["narrationToggle"].frame.minY - 16)
        shot("v191-chu-king-primary-source-and-safe-ending", reading)
        reading.terminate()

        let western = XCUIApplication()
        western.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        western.launch()
        XCTAssertTrue(western.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        western.buttons["globalSearch"].tap()
        let westernSearch = western.searchFields.firstMatch
        XCTAssertTrue(westernSearch.waitForExistence(timeout: 5)); westernSearch.tap(); westernSearch.typeText("班超")
        let banChao = western.buttons["search_person_han_banchao"]
        XCTAssertTrue(banChao.waitForExistence(timeout: 5)); banChao.tap()
        XCTAssertTrue(western.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: western)
        western.buttons["articleContents"].tap()
        let shanshan = western.buttons["鄯善夜袭是决断，也是越权暴力"]
        XCTAssertTrue(shanshan.exists); shanshan.tap()
        let violenceBoundary = western.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能把袭杀外交使团改写成无风险的友好交往")).firstMatch
        XCTAssertTrue(violenceBoundary.waitForExistence(timeout: 5))
        XCTAssertFalse(western.staticTexts["从这里继续"].exists)
        shot("v191-ban-chao-shanshan-violence-boundary", western)
    }

    @MainActor func testV192MiddleHanRegencyFrontierAndPalaceAccess() throws {
        let frontier = XCUIApplication()
        frontier.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        frontier.launch()
        XCTAssertTrue(frontier.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(frontier.staticTexts["从这里继续"].exists)
        frontier.buttons["globalSearch"].tap()
        let search = frontier.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("邓骘")
        let dengZhi = frontier.buttons["search_person_han_dengzhi"]
        XCTAssertTrue(dengZhi.waitForExistence(timeout: 5)); dengZhi.tap()
        XCTAssertTrue(frontier.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: frontier)
        frontier.buttons["articleContents"].tap()
        let qiangWar = frontier.buttons["羌战失败不是一名统帅的全部责任"]
        XCTAssertTrue(qiangWar.exists); qiangWar.tap()
        let frontierBoundary = frontier.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能据此把战争写成文明朝廷平定天生好乱的人群")).firstMatch
        XCTAssertTrue(frontierBoundary.waitForExistence(timeout: 5))
        shot("v192-deng-zhi-qiang-war-and-source-position", frontier)
        openChapterSources("han_dengzhi_3", in: frontier)
        let source = frontier.descendants(matching: .any)["source_v192_houhanshu87"]
        reach(source, in: frontier, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, frontier.buttons["narrationToggle"].frame.minY - 16)
        shot("v192-deng-zhi-primary-source-and-safe-ending", frontier)
        frontier.terminate()

        let palace = XCUIApplication()
        palace.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        palace.launch()
        XCTAssertTrue(palace.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        palace.buttons["globalSearch"].tap()
        let palaceSearch = palace.searchFields.firstMatch
        XCTAssertTrue(palaceSearch.waitForExistence(timeout: 5)); palaceSearch.tap(); palaceSearch.typeText("孙程")
        let sunCheng = palace.buttons["search_person_han_suncheng"]
        XCTAssertTrue(sunCheng.waitForExistence(timeout: 5)); sunCheng.tap()
        XCTAssertTrue(palace.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: palace)
        palace.buttons["articleContents"].tap()
        let palaceCoup = palace.buttons["十九人依靠的是门禁、刀兵和时间差"]
        XCTAssertTrue(palaceCoup.exists); palaceCoup.tap()
        let dialogueBoundary = palace.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能当作逐字录音")).firstMatch
        XCTAssertTrue(dialogueBoundary.waitForExistence(timeout: 5))
        XCTAssertFalse(palace.staticTexts["从这里继续"].exists)
        shot("v192-sun-cheng-palace-access-and-violence", palace)
    }

    @MainActor func testV193LateHanPalaceFinanceAndEvidenceBoundaries() throws {
        let regency = XCUIApplication()
        regency.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        regency.launch()
        XCTAssertTrue(regency.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(regency.staticTexts["从这里继续"].exists)
        regency.buttons["globalSearch"].tap()
        let search = regency.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("窦武")
        let douWu = regency.buttons["search_person_han_douwu"]
        XCTAssertTrue(douWu.waitForExistence(timeout: 5)); douWu.tap()
        XCTAssertTrue(regency.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: regency)
        regency.buttons["articleContents"].tap()
        let coup = regency.buttons["泄密之后，诏令与军队倒向谁"]
        XCTAssertTrue(coup.exists); coup.tap()
        let accessBoundary = regency.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "没有一条天然服从“正义”的军队")).firstMatch
        XCTAssertTrue(accessBoundary.waitForExistence(timeout: 5))
        shot("v193-dou-wu-palace-command-and-army", regency)
        openChapterSources("han_douwu_4", in: regency)
        let source = regency.descendants(matching: .any)["source_v193_houhanshu69"]
        reach(source, in: regency, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, regency.buttons["narrationToggle"].frame.minY - 16)
        shot("v193-dou-wu-primary-source-and-safe-ending", regency)
        regency.terminate()

        let finance = XCUIApplication()
        finance.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        finance.launch()
        XCTAssertTrue(finance.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        finance.buttons["globalSearch"].tap()
        let financeSearch = finance.searchFields.firstMatch
        XCTAssertTrue(financeSearch.waitForExistence(timeout: 5)); financeSearch.tap(); financeSearch.typeText("汉灵帝")
        let ling = finance.buttons["search_person_han_ling"]
        XCTAssertTrue(ling.waitForExistence(timeout: 5)); ling.tap()
        XCTAssertTrue(finance.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: finance)
        finance.buttons["articleContents"].tap()
        let officeSale = finance.buttons["西邸卖官为何不仅是道德丑闻"]
        XCTAssertTrue(officeSale.exists); officeSale.tap()
        let fiscalMechanism = finance.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "地方百姓承担制度外溢")).firstMatch
        XCTAssertTrue(fiscalMechanism.waitForExistence(timeout: 5))
        XCTAssertFalse(finance.staticTexts["从这里继续"].exists)
        shot("v193-ling-office-sale-and-local-cost", finance)
    }

    @MainActor func testV194LateHanStatePastorsAndImperialReturn() throws {
        let state = XCUIApplication()
        state.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        state.launch()
        XCTAssertTrue(state.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(state.staticTexts["从这里继续"].exists)
        state.buttons["globalSearch"].tap()
        let search = state.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("刘焉")
        let liuYan = state.buttons["search_person_han_liuyan_yizhou"]
        XCTAssertTrue(liuYan.waitForExistence(timeout: 5)); liuYan.tap()
        XCTAssertTrue(state.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: state)
        state.buttons["articleContents"].tap()
        let motive = state.buttons["列传没有隐藏其避乱动机"]
        XCTAssertTrue(motive.exists); motive.tap()
        let mixedMotive = state.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "动机混合不自动否定制度问题")).firstMatch
        XCTAssertTrue(mixedMotive.waitForExistence(timeout: 5))
        shot("v194-liu-yan-state-pastor-and-motive-boundary", state)
        openChapterSources("han_liuyan_yizhou_3", in: state)
        let source = state.descendants(matching: .any)["source_v194_houhanshu75"]
        reach(source, in: state, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, state.buttons["narrationToggle"].frame.minY - 16)
        shot("v194-liu-yan-source-and-safe-ending", state)
        state.terminate()

        let returnJourney = XCUIApplication()
        returnJourney.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        returnJourney.launch()
        XCTAssertTrue(returnJourney.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        returnJourney.buttons["globalSearch"].tap()
        let returnSearch = returnJourney.searchFields.firstMatch
        XCTAssertTrue(returnSearch.waitForExistence(timeout: 5)); returnSearch.tap(); returnSearch.typeText("汉献帝")
        let xian = returnJourney.buttons["search_person_han_xian"]
        XCTAssertTrue(xian.waitForExistence(timeout: 5)); xian.tap()
        XCTAssertTrue(returnJourney.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: returnJourney)
        returnJourney.buttons["articleContents"].tap()
        let eastward = returnJourney.buttons["东归把名义中央的贫困暴露出来"]
        XCTAssertTrue(eastward.exists); eastward.tap()
        let materialLimit = returnJourney.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "官员饥饿、宫室残破")).firstMatch
        XCTAssertTrue(materialLimit.waitForExistence(timeout: 5))
        XCTAssertFalse(returnJourney.staticTexts["从这里继续"].exists)
        shot("v194-xian-eastward-return-and-material-state", returnJourney)
    }

    @MainActor func testV195HanWeiTransitionAndOverviewWithoutDuplicateGuide() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        overview.buttons["dynasty_qing"].tap()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyDetail_qing"].waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.staticTexts["帝序与在位人物"].exists)
        XCTAssertFalse(overview.staticTexts["家族世系"].exists)
        XCTAssertFalse(overview.staticTexts["思想与遗珍"].exists)
        shot("v195-qing-overview-directly-enters-history", overview)
        overview.terminate()

        let reading = XCUIApplication()
        reading.launchArguments = ["--uitesting", "--ui-dynasty", "han"]
        reading.launch()
        XCTAssertTrue(reading.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        reading.buttons["globalSearch"].tap()
        let search = reading.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("荀彧")
        let xunYu = reading.buttons["search_person_han_xunyu"]
        XCTAssertTrue(xunYu.waitForExistence(timeout: 5)); xunYu.tap()
        XCTAssertTrue(reading.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: reading)
        reading.buttons["articleContents"].tap()
        let chapter = reading.buttons["迎献帝：复兴汉廷与增强曹操同时发生"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        let boundary = reading.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "同时服务两个并不永远一致的主体")).firstMatch
        XCTAssertTrue(boundary.waitForExistence(timeout: 5))
        XCTAssertFalse(reading.staticTexts["从这里继续"].exists)
        shot("v195-xun-yu-han-court-and-cao-cao", reading)
        openChapterSources("han_xunyu_2", in: reading)
        let source = reading.descendants(matching: .any)["source_v195_sanguozhi10"]
        reach(source, in: reading, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, reading.buttons["narrationToggle"].frame.minY - 16)
        shot("v195-xun-yu-source-and-safe-ending", reading)
    }

    @MainActor func testV196EarlyThreeKingdomsEvidenceAndOverviewHierarchy() throws {
        let reading = XCUIApplication()
        reading.launchArguments = ["--uitesting", "--ui-dynasty", "three_kingdoms"]
        reading.launch()
        XCTAssertTrue(reading.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(reading.staticTexts["从这里继续"].exists)
        reading.buttons["globalSearch"].tap()
        let search = reading.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("马谡")
        let maSu = reading.buttons["search_person_tk_masu"]
        XCTAssertTrue(maSu.waitForExistence(timeout: 5)); maSu.tap()
        XCTAssertTrue(reading.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: reading)
        reading.buttons["articleContents"].tap()
        let chapter = reading.buttons["死亡方式存在不能抹平的异文"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        let evidenceBoundary = reading.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能当作完整司法记录")).firstMatch
        XCTAssertTrue(evidenceBoundary.waitForExistence(timeout: 5))
        shot("v196-ma-su-death-evidence-boundary", reading)
        openChapterSources("tk_masu_5", in: reading)
        let source = reading.descendants(matching: .any)["source_v196_sgz39"]
        reach(source, in: reading, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, reading.buttons["narrationToggle"].frame.minY - 16)
        shot("v196-ma-su-primary-source-and-safe-ending", reading)
        reading.terminate()

        let responsibility = XCUIApplication()
        responsibility.launchArguments = ["--uitesting", "--ui-dynasty", "three_kingdoms"]
        responsibility.launch()
        XCTAssertTrue(responsibility.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        responsibility.buttons["globalSearch"].tap()
        let responsibilitySearch = responsibility.searchFields.firstMatch
        XCTAssertTrue(responsibilitySearch.waitForExistence(timeout: 5)); responsibilitySearch.tap(); responsibilitySearch.typeText("严畯")
        let yanJun = responsibility.buttons["search_person_tk_yanjun"]
        XCTAssertTrue(yanJun.waitForExistence(timeout: 5)); yanJun.tap()
        XCTAssertTrue(responsibility.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: responsibility)
        responsibility.buttons["articleContents"].tap()
        let refusal = responsibility.buttons["拒绝接替鲁肃是一种专业责任"]
        XCTAssertTrue(refusal.exists); refusal.tap()
        let professionalBoundary = responsibility.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "承认军政专业边界")).firstMatch
        XCTAssertTrue(professionalBoundary.waitForExistence(timeout: 5))
        XCTAssertFalse(responsibility.staticTexts["从这里继续"].exists)
        shot("v196-yan-jun-professional-responsibility", responsibility)
    }

    @MainActor func testV197LateThreeKingdomsHistoryAndSourceBoundaries() throws {
        let historiography = XCUIApplication()
        historiography.launchArguments = ["--uitesting", "--ui-dynasty", "three_kingdoms"]
        historiography.launch()
        XCTAssertTrue(historiography.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(historiography.staticTexts["从这里继续"].exists)
        historiography.buttons["globalSearch"].tap()
        let search = historiography.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("陈寿")
        let chenShou = historiography.buttons["search_person_tk_chenshou"]
        XCTAssertTrue(chenShou.waitForExistence(timeout: 5)); chenShou.tap()
        XCTAssertTrue(historiography.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: historiography)
        historiography.buttons["articleContents"].tap()
        let chapter = historiography.buttons["索米与私怨传闻不能用来取消整部史著"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        let boundary = historiography.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "缺少可独立核验的同期案卷")).firstMatch
        XCTAssertTrue(boundary.waitForExistence(timeout: 5))
        shot("v197-chen-shou-rumor-and-source-boundary", historiography)
        openChapterSources("tk_chenshou_5", in: historiography)
        let source = historiography.descendants(matching: .any)["source_v197_jinshu82"]
        reach(source, in: historiography, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, historiography.buttons["narrationToggle"].frame.minY - 16)
        shot("v197-chen-shou-primary-source-and-safe-ending", historiography)
        historiography.terminate()

        let nameLayer = XCUIApplication()
        nameLayer.launchArguments = ["--uitesting", "--ui-dynasty", "three_kingdoms"]
        nameLayer.launch()
        XCTAssertTrue(nameLayer.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        nameLayer.buttons["globalSearch"].tap()
        let nameSearch = nameLayer.searchFields.firstMatch
        XCTAssertTrue(nameSearch.waitForExistence(timeout: 5)); nameSearch.tap(); nameSearch.typeText("韦昭")
        let weiZhao = nameLayer.buttons["search_person_tk_weizhao"]
        XCTAssertTrue(weiZhao.waitForExistence(timeout: 5)); weiZhao.tap()
        XCTAssertTrue(nameLayer.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: nameLayer)
        nameLayer.buttons["articleContents"].tap()
        let nameChapter = nameLayer.buttons["为什么正文叫韦曜，后世多称韦昭"]
        XCTAssertTrue(nameChapter.exists); nameChapter.tap()
        let samePerson = nameLayer.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "两种写法指向同一人物")).firstMatch
        XCTAssertTrue(samePerson.waitForExistence(timeout: 5))
        XCTAssertFalse(nameLayer.staticTexts["从这里继续"].exists)
        shot("v197-wei-zhao-name-and-taboo-layer", nameLayer)
    }

    @MainActor func testV198WesternJinSequenceAndOverviewWithoutDuplicateGuide() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let jin = overview.buttons["dynasty_jin"]
        XCTAssertTrue(jin.waitForExistence(timeout: 5)); jin.tap()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyDetail_jin"].waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.staticTexts["帝序与在位人物"].exists)
        XCTAssertFalse(overview.staticTexts["家族世系"].exists)
        XCTAssertFalse(overview.staticTexts["思想与遗珍"].exists)
        XCTAssertEqual(overview.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        shot("v198-jin-overview-directly-enters-history", overview)
        overview.terminate()

        let princes = XCUIApplication()
        princes.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        princes.launch()
        XCTAssertTrue(princes.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(princes.staticTexts["从这里继续"].exists)
        princes.buttons["globalSearch"].tap()
        let search = princes.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("司马亮")
        let simaLiang = princes.buttons["search_person_jin_simaliang"]
        XCTAssertTrue(simaLiang.waitForExistence(timeout: 5)); simaLiang.tap()
        XCTAssertTrue(princes.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: princes)
        princes.buttons["articleContents"].tap()
        let sequence = princes.buttons["司马亮是八王序列的开端但不是长期混战者"]
        XCTAssertTrue(sequence.exists); sequence.tap()
        let boundary = princes.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "容易制造同时参战错觉")).firstMatch
        XCTAssertTrue(boundary.waitForExistence(timeout: 5))
        XCTAssertFalse(princes.staticTexts["从这里继续"].exists)
        shot("v198-sima-liang-sequential-eight-princes", princes)
        openChapterSources("jin_simaliang_5", in: princes)
        let source = princes.descendants(matching: .any)["source_v198_js59"]
        reach(source, in: princes, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, princes.buttons["narrationToggle"].frame.minY - 16)
        shot("v198-sima-liang-source-and-safe-ending", princes)
        princes.terminate()

        let policy = XCUIApplication()
        policy.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        policy.launch()
        XCTAssertTrue(policy.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        policy.buttons["globalSearch"].tap()
        let policySearch = policy.searchFields.firstMatch
        XCTAssertTrue(policySearch.waitForExistence(timeout: 5)); policySearch.tap(); policySearch.typeText("江统")
        let jiangTong = policy.buttons["search_person_jin_jiangtong"]
        XCTAssertTrue(jiangTong.waitForExistence(timeout: 5)); jiangTong.tap()
        XCTAssertTrue(policy.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: policy)
        policy.buttons["articleContents"].tap()
        let prophecy = policy.buttons["后来战乱不能反向证明族群预言"]
        XCTAssertTrue(prophecy.exists); prophecy.tap()
        let evidence = policy.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不等于排斥性因果模型得到验证")).firstMatch
        XCTAssertTrue(evidence.waitForExistence(timeout: 5))
        XCTAssertFalse(policy.staticTexts["从这里继续"].exists)
        shot("v198-jiang-tong-policy-and-prophecy-boundary", policy)
    }

    @MainActor func testV199EarlyEasternJinResponsibilityAndOverviewWithoutGuide() throws {
        let overview = XCUIApplication()
        overview.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        overview.launch()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        let jin = overview.buttons["dynasty_jin"]
        XCTAssertTrue(jin.waitForExistence(timeout: 5)); jin.tap()
        XCTAssertTrue(overview.descendants(matching: .any)["dynastyDetail_jin"].waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.staticTexts["帝序与在位人物"].exists)
        XCTAssertFalse(overview.staticTexts["家族世系"].exists)
        XCTAssertFalse(overview.staticTexts["思想与遗珍"].exists)
        XCTAssertEqual(overview.tabBars.buttons.allElementsBoundByIndex.map(\.label), ["朝代", "帝序", "家族", "遗珍"])
        shot("v199-jin-overview-keeps-only-four-fixed-destinations", overview)
        overview.terminate()

        let idiom = XCUIApplication()
        idiom.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        idiom.launch()
        XCTAssertTrue(idiom.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        idiom.buttons["globalSearch"].tap()
        let idiomSearch = idiom.searchFields.firstMatch
        XCTAssertTrue(idiomSearch.waitForExistence(timeout: 5)); idiomSearch.tap(); idiomSearch.typeText("庾亮")
        let yuLiang = idiom.buttons["search_person_jin_yuliang"]
        XCTAssertTrue(yuLiang.waitForExistence(timeout: 5)); yuLiang.tap()
        XCTAssertTrue(idiom.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: idiom)
        idiom.buttons["articleContents"].tap()
        let thunderPool = idiom.buttons["‘无过雷池一步’原本是误判中的军令"]
        XCTAssertTrue(thunderPool.exists); thunderPool.tap()
        let context = idiom.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "脱离失败决策成为中性格言")).firstMatch
        XCTAssertTrue(context.waitForExistence(timeout: 5))
        XCTAssertFalse(idiom.staticTexts["从这里继续"].exists)
        shot("v199-yu-liang-thunder-pool-context", idiom)
        openChapterSources("jin_yuliang_3", in: idiom)
        let source = idiom.descendants(matching: .any)["source_v199_js73"]
        reach(source, in: idiom, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, idiom.buttons["narrationToggle"].frame.minY - 16)
        shot("v199-yu-liang-source-and-safe-ending", idiom)
        idiom.terminate()

        let childEmperor = XCUIApplication()
        childEmperor.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        childEmperor.launch()
        XCTAssertTrue(childEmperor.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        childEmperor.buttons["globalSearch"].tap()
        let emperorSearch = childEmperor.searchFields.firstMatch
        XCTAssertTrue(emperorSearch.waitForExistence(timeout: 5)); emperorSearch.tap(); emperorSearch.typeText("晋成帝")
        let emperor = childEmperor.buttons["search_person_jin_chengdi"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5)); emperor.tap()
        XCTAssertTrue(childEmperor.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: childEmperor)
        childEmperor.buttons["articleContents"].tap()
        let responsibility = childEmperor.buttons["征苏峻是辅政失败而非幼帝个人政策"]
        XCTAssertTrue(responsibility.exists); responsibility.tap()
        let boundary = childEmperor.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能归到没有实际决策能力的儿童皇帝身上")).firstMatch
        XCTAssertTrue(boundary.waitForExistence(timeout: 5))
        shot("v199-chengdi-child-emperor-responsibility-boundary", childEmperor)
    }

    @MainActor func testV200MiddleEasternJinRegencyAndDepositionBoundaries() throws {
        let regency = XCUIApplication()
        regency.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        regency.launch()
        XCTAssertTrue(regency.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(regency.staticTexts["从这里继续"].exists)
        regency.buttons["globalSearch"].tap()
        let regencySearch = regency.searchFields.firstMatch
        XCTAssertTrue(regencySearch.waitForExistence(timeout: 5)); regencySearch.tap(); regencySearch.typeText("褚蒜子")
        let empress = regency.buttons["search_person_jin_chusuanzi"]
        XCTAssertTrue(empress.waitForExistence(timeout: 5)); empress.tap()
        XCTAssertTrue(regency.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: regency)
        regency.buttons["articleContents"].tap()
        let regencyChapter = regency.buttons["临朝是制度位置而不是个人独裁的同义词"]
        XCTAssertTrue(regencyChapter.exists); regencyChapter.tap()
        let sharedPower = regency.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "材料不足以把每次任命、战争和税令都写成她的个人政策")).firstMatch
        XCTAssertTrue(sharedPower.waitForExistence(timeout: 5))
        shot("v200-chu-suanzi-regency-is-not-personal-rule", regency)
        openChapterSources("jin_chusuanzi_2", in: regency)
        let empressSource = regency.descendants(matching: .any)["source_v200_js32"]
        reach(empressSource, in: regency, attempts: 8)
        XCTAssertTrue(empressSource.exists)
        XCTAssertLessThanOrEqual(empressSource.frame.maxY, regency.buttons["narrationToggle"].frame.minY - 16)
        shot("v200-chu-suanzi-source-and-safe-ending", regency)
        regency.terminate()

        let deposition = XCUIApplication()
        deposition.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        deposition.launch()
        XCTAssertTrue(deposition.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        deposition.buttons["globalSearch"].tap()
        let depositionSearch = deposition.searchFields.firstMatch
        XCTAssertTrue(depositionSearch.waitForExistence(timeout: 5)); depositionSearch.tap(); depositionSearch.typeText("司马奕")
        let deposedEmperor = deposition.buttons["search_person_jin_feidi"]
        XCTAssertTrue(deposedEmperor.waitForExistence(timeout: 5)); deposedEmperor.tap()
        XCTAssertTrue(deposition.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: deposition)
        deposition.buttons["articleContents"].tap()
        let depositionChapter = deposition.buttons["废立罪状集中攻击生育与亲子身份"]
        XCTAssertTrue(depositionChapter.exists); depositionChapter.tap()
        let medicalBoundary = deposition.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不是医学检查或亲子鉴定")).firstMatch
        XCTAssertTrue(medicalBoundary.waitForExistence(timeout: 5))
        XCTAssertFalse(deposition.staticTexts["从这里继续"].exists)
        shot("v200-haixi-deposition-evidence-boundary", deposition)
    }

    @MainActor func testV201FeishuiDistributedCommandAndCaptiveBoundaries() throws {
        let command = XCUIApplication()
        command.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        command.launch()
        XCTAssertTrue(command.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(command.staticTexts["从这里继续"].exists)
        command.buttons["globalSearch"].tap()
        let emperorSearch = command.searchFields.firstMatch
        XCTAssertTrue(emperorSearch.waitForExistence(timeout: 5)); emperorSearch.tap(); emperorSearch.typeText("司马曜")
        let emperor = command.buttons["search_person_jin_xiaowudi"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5)); emperor.tap()
        XCTAssertTrue(command.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: command)
        command.buttons["articleContents"].tap()
        let commandChapter = command.buttons["淝水时皇帝在位但不在前线指挥"]
        XCTAssertTrue(commandChapter.exists); commandChapter.tap()
        let commandBoundary = command.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能因此把战术决定写成皇帝亲自指挥")).firstMatch
        XCTAssertTrue(commandBoundary.waitForExistence(timeout: 5))
        shot("v201-xiaowu-distributed-command-boundary", command)
        openChapterSources("jin_xiaowudi_4", in: command)
        let emperorSource = command.descendants(matching: .any)["source_v201_js9"]
        reach(emperorSource, in: command, attempts: 8)
        XCTAssertTrue(emperorSource.exists)
        XCTAssertLessThanOrEqual(emperorSource.frame.maxY, command.buttons["narrationToggle"].frame.minY - 16)
        shot("v201-xiaowu-source-and-safe-ending", command)
        command.terminate()

        let captive = XCUIApplication()
        captive.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        captive.launch()
        XCTAssertTrue(captive.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        captive.buttons["globalSearch"].tap()
        let captiveSearch = captive.searchFields.firstMatch
        XCTAssertTrue(captiveSearch.waitForExistence(timeout: 5)); captiveSearch.tap(); captiveSearch.typeText("朱序")
        let defender = captive.buttons["search_person_jin_zhuxu"]
        XCTAssertTrue(defender.waitForExistence(timeout: 5)); defender.tap()
        XCTAssertTrue(captive.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: captive)
        captive.buttons["articleContents"].tap()
        let captiveChapter = captive.buttons["被俘后任官不是简单自愿投降标签"]
        XCTAssertTrue(captiveChapter.exists); captiveChapter.tap()
        let captiveBoundary = captive.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "可能包含强制、求生和有限选择")).firstMatch
        XCTAssertTrue(captiveBoundary.waitForExistence(timeout: 5))
        XCTAssertFalse(captive.staticTexts["从这里继续"].exists)
        shot("v201-zhu-xu-captive-service-boundary", captive)
    }

    @MainActor func testV202LateEasternJinConnectsRegionalWarAndJinSongTransition() throws {
        let huanChu = XCUIApplication()
        huanChu.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        huanChu.launch()
        XCTAssertTrue(huanChu.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        XCTAssertFalse(huanChu.staticTexts["从这里继续"].exists)
        huanChu.buttons["globalSearch"].tap()
        let huanSearch = huanChu.searchFields.firstMatch
        XCTAssertTrue(huanSearch.waitForExistence(timeout: 5)); huanSearch.tap(); huanSearch.typeText("桓玄")
        let huanXuan = huanChu.buttons["search_person_jin_huanxuan"]
        XCTAssertTrue(huanXuan.waitForExistence(timeout: 5)); huanXuan.tap()
        XCTAssertTrue(huanChu.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: huanChu)
        huanChu.buttons["articleContents"].tap()
        let aftermath = huanChu.buttons["败亡之后战争又持续一年"]
        XCTAssertTrue(aftermath.exists); aftermath.tap()
        let networkBoundary = huanChu.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "清除它远比刺杀一人复杂")).firstMatch
        XCTAssertTrue(networkBoundary.waitForExistence(timeout: 5))
        shot("v202-huan-xuan-network-and-war-aftermath", huanChu)
        openChapterSources("jin_huanxuan_v202_6", in: huanChu)
        let huanSource = huanChu.descendants(matching: .any)["source_v202_js85"]
        reach(huanSource, in: huanChu, attempts: 8)
        XCTAssertTrue(huanSource.exists)
        XCTAssertLessThanOrEqual(huanSource.frame.maxY, huanChu.buttons["narrationToggle"].frame.minY - 16)
        shot("v202-huan-xuan-source-and-safe-ending", huanChu)
        huanChu.terminate()

        let transition = XCUIApplication()
        transition.launchArguments = ["--uitesting", "--ui-dynasty", "jin"]
        transition.launch()
        XCTAssertTrue(transition.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        transition.buttons["globalSearch"].tap()
        let transitionSearch = transition.searchFields.firstMatch
        XCTAssertTrue(transitionSearch.waitForExistence(timeout: 5)); transitionSearch.tap(); transitionSearch.typeText("晋恭帝")
        let gongdi = transition.buttons["search_person_jin_gongdi"]
        XCTAssertTrue(gongdi.waitForExistence(timeout: 5)); gongdi.tap()
        XCTAssertTrue(transition.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: transition)
        transition.buttons["articleContents"].tap()
        let transitionChapter = transition.buttons["东晋终结要从制度空心化理解"]
        XCTAssertTrue(transitionChapter.exists); transitionChapter.tap()
        let transitionBoundary = transition.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "实际权力转移早已分阶段完成")).firstMatch
        XCTAssertTrue(transitionBoundary.waitForExistence(timeout: 5))
        XCTAssertFalse(transition.staticTexts["从这里继续"].exists)
        shot("v202-gongdi-transition-is-not-one-night-collapse", transition)
    }

    @MainActor func testV203EarlyLiuSongKeepsOverviewLeanAndShowsYuanjiaCosts() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["dynasty_northern_southern"].tap()
        let overview = app.descendants(matching: .any)["dynastyDetail_northern_southern"]
        XCTAssertTrue(overview.waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        shot("v203-dynasty-overview-without-duplicate-guide", app)

        app.navigationBars.buttons.firstMatch.tap()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("刘义隆")
        let emperor = app.buttons["search_person_ns_song_wen"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5)); emperor.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let war = app.buttons["450年大战把治理积累推向边界"]
        XCTAssertTrue(war.exists); war.tap()
        let cost = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "所谓元嘉之治在这里受到真实消耗")).firstMatch
        XCTAssertTrue(cost.waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从这里继续"].exists)
        shot("v203-wendi-war-and-civilian-costs", app)
        openChapterSources("ns_song_wen_v203_5", in: app)
        let source = app.descendants(matching: .any)["source_v203_ss5"]
        reach(source, in: app, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY - 16)
        shot("v203-wendi-source-and-safe-ending", app)
    }

    @MainActor func testV204LateLiuSongShowsRivalCourtsAndEvidenceBoundary() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["dynasty_northern_southern"].tap()
        let overview = app.descendants(matching: .any)["dynastyDetail_northern_southern"]
        XCTAssertTrue(overview.waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        shot("v204-overview-keeps-four-tab-navigation-only", app)

        app.navigationBars.buttons.firstMatch.tap()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("刘彧")
        let emperor = app.buttons["search_person_ns_song_ming"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5)); emperor.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["建康拥立不等于全国承认"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        let parallel = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "全国性内战")).firstMatch
        XCTAssertTrue(parallel.waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从这里继续"].exists)
        shot("v204-mingdi-rival-courts-not-local-rebellion", app)
        openChapterSources("ns_song_ming_v204_1", in: app)
        let source = app.descendants(matching: .any)["source_v204_ss8"]
        reach(source, in: app, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY - 16)
        shot("v204-mingdi-source-and-safe-ending", app)
    }

    @MainActor func testV205SouthernQiConnectsRegistrationAndTransition() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["dynasty_northern_southern"].tap()
        let overview = app.descendants(matching: .any)["dynastyDetail_northern_southern"]
        XCTAssertTrue(overview.waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_northern_southern"].exists)
        shot("v205-overview-has-no-duplicate-text-guide", app)

        app.navigationBars.buttons.firstMatch.tap()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("萧赜")
        let emperor = app.buttons["search_person_ns_qi_wu"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5)); emperor.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["检籍是高帝遗政而非武帝新创"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        let correction = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "改革并非一次完成")).firstMatch
        XCTAssertTrue(correction.waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从这里继续"].exists)
        shot("v205-wudi-registration-correction", app)
        openChapterSources("ns_qi_wu_v205_2", in: app)
        let source = app.descendants(matching: .any)["source_v205_nqs3"]
        reach(source, in: app, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY - 16)
        shot("v205-wudi-source-and-safe-ending", app)
    }

    @MainActor func testV206EarlyLiangShowsEngineeringCostAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["dynasty_northern_southern"].tap()
        let overview = app.descendants(matching: .any)["dynastyDetail_northern_southern"]
        XCTAssertTrue(overview.waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_northern_southern"].exists)
        shot("v206-overview-keeps-only-fixed-tab-navigation", app)

        app.navigationBars.buttons.firstMatch.tap()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("萧衍")
        let emperor = app.buttons["search_person_ns_liang_wu"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5)); emperor.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["浮山堰暴露宏大工程的风险"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        let cost = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "死亡和下游灾害不能从军事奇谋中删去")).firstMatch
        XCTAssertTrue(cost.waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从这里继续"].exists)
        shot("v206-fushan-dam-engineering-and-human-cost", app)
        openChapterSources("ns_liang_wu_v206_4", in: app)
        let source = app.descendants(matching: .any)["source_v206_ls2"]
        reach(source, in: app, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY - 16)
        shot("v206-fushan-source-and-safe-ending", app)
    }

    @MainActor func testV207MidLiangSeparatesNorthernExpeditionFromLegend() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["dynasty_northern_southern"].tap()
        let overview = app.descendants(matching: .any)["dynastyDetail_northern_southern"]
        XCTAssertTrue(overview.waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_northern_southern"].exists)
        shot("v207-overview-still-has-no-duplicate-guide", app)

        app.navigationBars.buttons.firstMatch.tap()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("陈庆之")
        let generalRow = app.buttons["search_person_ns_chen_qingzhi"]
        XCTAssertTrue(generalRow.waitForExistence(timeout: 5)); generalRow.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["进入洛阳不等于建立稳定统治"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        let boundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "远征的结构性限制")).firstMatch
        XCTAssertTrue(boundary.waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从这里继续"].exists)
        shot("v207-chen-qingzhi-expedition-and-governance-boundary", app)
        openChapterSources("ns_chen_qingzhi_v207_4", in: app)
        let source = app.descendants(matching: .any)["source_v207_ls32"]
        reach(source, in: app, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY - 16)
        shot("v207-chen-qingzhi-source-and-safe-ending", app)
    }

    @MainActor func testV208LiangCollapseKeepsCulturalLossEvidenceBounded() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["dynasty_northern_southern"].tap()
        let overview = app.descendants(matching: .any)["dynastyDetail_northern_southern"]
        XCTAssertTrue(overview.waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_northern_southern"].exists)
        shot("v208-overview-keeps-only-four-fixed-destinations", app)

        app.navigationBars.buttons.firstMatch.tap()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("萧绎")
        let emperor = app.buttons["search_person_ns_liang_yuan"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5)); emperor.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["焚书行为不能替全部文化损失背锅"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        let boundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "数字与对白未必可精确核验")).firstMatch
        XCTAssertTrue(boundary.waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从这里继续"].exists)
        shot("v208-jiangling-books-separates-decision-from-total-loss", app)
        openChapterSources("ns_liang_yuan_v208_7", in: app)
        let source = app.descendants(matching: .any)["source_v208_zztj165"]
        reach(source, in: app, attempts: 8)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY - 16)
        shot("v208-jiangling-source-and-safe-ending", app)
    }

    @MainActor private func revealAboveTabBar(_ row: XCUIElement, in app: XCUIApplication) {
        let tabBar = app.tabBars.firstMatch
        let navigationBar = app.navigationBars.firstMatch
        let middle = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.53))
        let lower = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.73))
        let upper = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.33))
        for _ in 0..<8 {
            if !row.exists {
                app.swipeUp()
                continue
            }
            let frame = row.frame
            let top = navigationBar.frame.maxY + 12
            let bottom = tabBar.frame.minY - 12
            if row.isHittable && frame.minY > top && frame.maxY < bottom { break }
            middle.press(forDuration: 0.1, thenDragTo: frame.minY <= top ? lower : upper,
                         withVelocity: .slow, thenHoldForDuration: 0.1)
        }
        XCTAssertTrue(row.isHittable)
        XCTAssertGreaterThan(row.frame.minY, navigationBar.frame.maxY + 12)
        XCTAssertLessThan(row.frame.maxY, tabBar.frame.minY - 12)
    }

    @MainActor func testV299TangChapterOpensArchaeology() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        XCTAssertTrue(tang.waitForExistence(timeout: 5))
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-xiantong-reconstruction"]
        XCTAssertTrue(chapter.waitForExistence(timeout: 5))
        chapter.tap()
        XCTAssertTrue(app.staticTexts["从海门进军到大罗营建"].isHittable)
        let reading = app.buttons["dynastyReading_v299_obj_dala"]
        revealAboveTabBar(reading, in: app)
        shot("v299-tang-related-readings", app)
        reading.tap()
        guard app.staticTexts["河内大罗时期砖瓦与水井"].waitForExistence(timeout: 5) else {
            return XCTFail("朝代专题未打开大罗时期遗存条目")
        }
        assertReadingText("一口深约5.9米", also: "排水沟", in: app)
        assertReadingText("来自一个较长时期", also: "推考性质", in: app)
        shot("v299-dala-archaeology", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let fieldReport = app.buttons["source_v299_layer"]
        reach(fieldReport, in: app)
        XCTAssertTrue(fieldReport.isHittable)
        XCTAssertTrue(app.staticTexts["sourceKind_v299_layer"].label.contains("考古与遗产"))
        shot("v299-dala-excavation-sources", app)
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(reading.waitForExistence(timeout: 5))
        XCTAssertTrue(reading.isHittable)
    }

    @MainActor func testV309TangQianningChapterOpensTheMuseumIronCertificate() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-qianning-huainan-and-yuezhou"]
        reach(chapter, in: app, attempts: 16)
        chapter.tap()
        let iron = app.buttons["dynastyReading_v54_obj_qianling"]
        revealAboveTabBar(iron, in: app)
        shot("v309-tang-southern-readings", app)
        iron.tap()
        XCTAssertTrue(app.staticTexts["典籍文书"].waitForExistence(timeout: 5))
        assertReadingText("乾宁四年（897）八月", also: "彭城郡王", in: app)
        assertReadingText("宽29.8厘米", also: "子孙可免三次", in: app)
        shot("v309-iron-certificate", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let original = app.buttons["source_v309_iron"]
        revealAboveTabBar(original, in: app)
        XCTAssertTrue(original.label.contains("中国国家博物馆"))
        XCTAssertTrue(app.staticTexts["sourceKind_v309_iron"].label.contains("文博机构"))
        shot("v309-iron-museum-source", app)
    }

    @MainActor func testV344CrownReadingDistinguishesDecreeRiteAndAccession() {
        let app = openSearchEvent("赵恒在朝元殿受皇太子册宝", id: "v344_crown_rite")
        openEventGuide("v344_obj_crown", title: "赵元侃何时改名赵恒，何时受册和即位", in: app)
        assertReadingText("995年八月壬辰", also: "九月丁卯", in: app)
        assertReadingText("997年三月癸巳", also: "实录、国史旧文不载", in: app)
        shot("v344-crown", app)
    }

    @MainActor func testV344LingzhouGuideSeparatesSupplyLossFromTheSiege() {
        let app = openSearchEvent("李继迁在浦洛河截宋军粮运", id: "v344_puluo")
        openEventGuide("v344_obj_ling", title: "灵州为何一再要粮，朝廷为何争论守弃", in: app)
        assertReadingText("袭扰宋军转运", also: "灵州当时仍由宋方守住", in: app)
        assertReadingText("窦神宝使人在河外购粮", also: "牲畜损失、春耕在即", in: app)
        shot("v344-ling", app)
    }

    @MainActor func testV344TaxLedgerShowsCountyRecordsAndPrefecturalReview() {
        let app = openSearchEvent("宋颁州县两税长卷格式", id: "v344_tax_books")
        openEventGuide("v344_obj_accounts", title: "从一册两税长卷认识宋初州县财计", in: app)
        assertReadingText("县里造册送州复核", also: "州印盖在纸缝", in: app)
        assertReadingText("合计七十一事", also: "给陈恕商议", in: app)
        shot("v344-accounts", app)
    }

    @MainActor func testV344WaterTransportKeepsTheAnnualNumberAndCounteraccount() {
        let app = openSearchEvent("宋太宗询汴河沿革", id: "v344_canal")
        openEventGuide("v344_obj_water", title: "汴河粮船如何供给开封", in: app)
        assertReadingText("五百八十万石", also: "常规岁额", in: app)
        assertReadingText("李焘在张洎奏下附王曾", also: "上行重载困难", in: app)
        shot("v344-water", app)
    }

    @MainActor func testV344LuDuanLongReadIdentifiesTheSourcesForTheDispute() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("吕端")
        let person = app.buttons["search_person_v344_lu_duan"]
        guard person.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示吕端") }
        person.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["即位当天的叙事从哪里来"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("吕诲给先人作的补传", also: "早期实录和国史没有这段", in: app)
        shot("v344-lu-duan", app)
    }

    @MainActor func testV344YongxiReadingDistinguishesNamingAndInterment() {
        let app = openSearchEvent("宋葬太宗于永熙陵", id: "v344_tomb_burial")
        openEventGuide("v344_obj_tomb", title: "永熙陵的神道石刻与山陵礼", in: app)
        assertReadingText("四月吕端上陵名永熙", also: "十月己酉下葬", in: app)
        assertReadingText("巩义西村镇滹沱村", also: "神道石像生", in: app)
        shot("v344-tomb", app)
    }

    @MainActor func testV351YongzhengConstellationRecentersAndSeparatesSuccession() {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "qing"]
        app.launch()
        XCTAssertTrue(app.tabBars.buttons["家族"].waitForExistence(timeout: 10))
        app.tabBars.buttons["家族"].tap()
        let entry = app.buttons["yongzhengConstellation"]
        XCTAssertTrue(entry.waitForExistence(timeout: 5))
        entry.tap()

        let focus = app.descendants(matching: .any)["constellationFocus"].firstMatch
        XCTAssertTrue(focus.waitForExistence(timeout: 5))
        XCTAssertTrue(focus.label.contains("胤禛"))
        XCTAssertFalse(app.tabBars.firstMatch.exists)
        XCTAssertTrue(app.buttons["constellationPerson_q_hongshi"].isHittable)
        XCTAssertTrue(app.buttons["constellationPerson_q_qianlong"].isHittable)
        XCTAssertTrue(app.buttons["constellationPerson_q_hongzhou"].isHittable)
        shot("v351-yongzheng-constellation", app)

        app.buttons["constellationPerson_q_hongshi"].tap()
        XCTAssertTrue(focus.label.contains("弘时"))
        XCTAssertTrue(app.buttons["constellationPerson_q_lishi"].label.contains("母亲"))
        XCTAssertTrue(app.buttons["constellationPerson_q_yongzheng"].label.contains("父亲"))
        shot("v351-hongshi-constellation", app)

        app.buttons["constellationSuccession"].tap()
        XCTAssertTrue(app.buttons["constellationReign_q_yongzheng"].isSelected)
        XCTAssertTrue(app.buttons["constellationReign_q_kangxi"].isHittable)
        XCTAssertFalse(app.buttons["constellationPerson_q_hongshi"].exists)
        app.buttons["constellationReign_q_qianlong"].tap()
        XCTAssertTrue(app.buttons["constellationReign_q_qianlong"].isSelected)
        XCTAssertTrue(app.buttons["constellationPersonDetail"].label.contains("弘历"))
        shot("v351-qianlong-succession", app)

        app.buttons["constellationKinship"].tap()
        XCTAssertTrue(focus.label.contains("弘时"))
        app.buttons["constellationReset"].tap()
        XCTAssertTrue(focus.label.contains("胤禛"))
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(app.tabBars.buttons["家族"].waitForExistence(timeout: 5))
    }

    @MainActor func testV349RenzongShowsBirthMotherAndFosterMother() {
        let app = openSearchEvent("李氏生皇子赵受益", id: "v349_birth")
        XCTAssertTrue(app.staticTexts["大中祥符三年四月14日辛酉（1010）"].exists)
        openEventGuide("v349_obj_family", title: "仁宗的生母与真宗册立刘氏", in: app)
        assertReadingText("李氏生育、刘氏主理抚养", also: "杨氏保视", in: app)
        let renzong = app.buttons["explore_s_renzong"]
        revealAboveTabBar(renzong, in: app)
        renzong.tap()
        let relationships = app.buttons["category_relationships"]
        revealAboveTabBar(relationships, in: app)
        relationships.tap()
        let mother = app.buttons["parent_v349_li_chenfei"]
        let fosterMother = app.buttons["parent_v349_liu_empress"]
        revealAboveTabBar(mother, in: app)
        XCTAssertTrue(mother.label.contains("母亲"))
        revealAboveTabBar(fosterMother, in: app)
        XCTAssertTrue(fosterMother.label.contains("嗣母"))
        shot("v349-renzong-parents", app)
    }

    @MainActor func testV349ZhenzongShowsSixSonsAndGuosSon() {
        let app = openSearchEvent("真宗立刘德妃为皇后", id: "v349_empress")
        openEventGuide("v349_obj_family", title: "仁宗的生母与真宗册立刘氏", in: app)
        assertReadingText("十二月丁亥立为皇后", also: "相隔两年有余", in: app)
        let zhenzong = app.buttons["explore_s_zhenzong"]
        revealAboveTabBar(zhenzong, in: app)
        zhenzong.tap()
        let relationships = app.buttons["category_relationships"]
        revealAboveTabBar(relationships, in: app)
        relationships.tap()
        let children = app.buttons["allChildren"]
        revealAboveTabBar(children, in: app)
        XCTAssertTrue(children.label.contains("收录6位"))
        children.tap()
        let prince = app.staticTexts["赵祐"]
        reach(prince, in: app)
        XCTAssertTrue(app.staticTexts["赵禔"].exists)
        XCTAssertTrue(app.staticTexts["赵祯"].exists)
        shot("v349-zhenzong-sons", app)
        prince.tap()
        let hero = app.buttons["personHero"]
        revealAboveTabBar(hero, in: app)
        hero.tap()
        XCTAssertEqual(app.staticTexts["personName"].label, "赵祐")
        revealAboveTabBar(relationships, in: app)
        relationships.tap()
        let mother = app.buttons["parent_v349_guo_empress"]
        revealAboveTabBar(mother, in: app)
        XCTAssertTrue(mother.label.contains("郭皇后"))
        XCTAssertTrue(mother.label.contains("母亲"))
        mother.tap()
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["从郭家到襄邸"].waitForExistence(timeout: 5))
        shot("v349-guo-reading", app)
    }

    @MainActor func testV349PortraitPreservesMuseumAttribution() {
        let app = openSearchEvent("李氏生皇子赵受益", id: "v349_birth")
        openEventGuide("v349_obj_portrait", title: "宋真宗后坐像", in: app)
        XCTAssertTrue(app.images["artifactImage"].exists)
        shot("v349-portrait", app)
        assertReadingText("根据王恽书画目录", also: "考订此幅为李皇后像", in: app)
        assertReadingText("国立故宫博物院，台北", also: "CC BY 4.0", in: app)
    }

    @MainActor func testV349ThangLongConnectsToExcavatedRoofDecoration() {
        let app = openSearchEvent("李公蕴从华闾迁都升龙", id: "v349_thang_long")
        openEventGuide("v349_obj_phoenix", title: "升龙皇城李朝凤纹陶饰", in: app)
        XCTAssertTrue(app.images["artifactImage"].exists)
        shot("v349-phoenix", app)
        assertReadingText("顺天元年迁都以后", also: "具体制作年份并未见记载", in: app)
        assertReadingText("Damian Vo 摄", also: "CC BY-SA 4.0", in: app)
    }

    @MainActor func testV349GoryeoAndLiaoAccountsRemainDistinguishable() {
        let app = openSearchEvent("辽军进入高丽开京", id: "v349_gaegyeong")
        XCTAssertTrue(app.staticTexts["高丽显宗二年正月1日乙亥（1011）"].exists)
        openEventGuide("v349_obj_war", title: "辽军渡鸭绿江与高丽都城失守", in: app)
        assertReadingText("乙酉渡江、丙戌擒康肇", also: "己亥康兆在通州被擒", in: app)
        assertReadingText("高丽境内的广州", also: "次年正月朔明记班师", in: app)
        shot("v349-goryeo", app)
    }

    @MainActor func testV349FenyinReadingConnectsSunShiMemorialToRites() {
        let app = openSearchEvent("真宗在汾阴祭后土地祇", id: "v349_fen_rite")
        XCTAssertTrue(app.staticTexts["大中祥符四年二月17日辛酉（1011）"].exists)
        openEventGuide("v349_obj_west", title: "从泰山东封读到汾阴祀后土", in: app)
        assertReadingText("西行将举、京师近郡旱而粮贵", also: "远离京师及动用民力", in: app)
        assertReadingText("宝鼎县建为庆成军", also: "免役减赋", in: app)
        shot("v349-fenyin", app)
    }

    @MainActor func testV349CharcoalReadsPriceAndCrowdMeasures() {
        let app = openSearchEvent("东京严寒时发官炭半价卖给居民", id: "v349_charcoal")
        openEventGuide("v349_obj_relief", title: "从粮仓分场到冬季平价售炭", in: app)
        assertReadingText("原来的七处有拥堵", also: "朝廷增至十四处", in: app)
        assertReadingText("按市价一半发卖库炭", also: "加派军校巡护", in: app)
        shot("v349-relief", app)
    }

    @MainActor func testV348FengshanReadsTheTwoRitesOnSeparateDays() {
        let app = openSearchEvent("宋真宗在社首山禅祭皇地祇", id: "v348_shan")
        XCTAssertTrue(app.staticTexts["大中祥符元年十月25日壬子（1008）"].exists)
        openEventGuide("v348_obj_rites", title: "泰山祭天与社首祭地分在两日", in: app)
        shot("v348-rites", app)
        assertReadingText("泰山上设圜台", also: "祭昊天上帝", in: app)
        assertReadingText("翌日真宗到社首山", also: "禅礼", in: app)
    }

    @MainActor func testV348YellowSilkReportsDistinguishPalaceAndTaishan() {
        let app = openSearchEvent("王钦若奏报在泰山发现黄素", id: "v348_mountain_report")
        openEventGuide("v348_obj_origins", title: "两地黄帛与宋真宗封禅之议", in: app)
        assertReadingText("左承天门有黄帛", also: "出自皇帝自述", in: app)
        assertReadingText("四月朝廷已下诏定十月东封", also: "六月王钦若奏称木工董祚", in: app)
        shot("v348-origins", app)
    }

    @MainActor func testV348TaxReliefConnectsToRoadAndFarmOrders() {
        let app = openSearchEvent("东封礼毕，宋颁赦并按地减税", id: "v348_remission")
        openEventGuide("v348_obj_supply", title: "东封所需的粮草、道路和州县差役", in: app)
        assertReadingText("汴、蔡、御河", also: "兖、郓兵承担山下差役", in: app)
        assertReadingText("修行宫不得占民田", also: "减免另有等差", in: app)
        shot("v348-supply", app)
    }

    @MainActor func testV348ExaminationSeparatesSealingAndRescoring() {
        let app = openSearchEvent("礼部贡举另派官封印卷首", id: "v348_sealed")
        openEventGuide("v348_obj_exam", title: "贡院里谁封卷，谁复考", in: app)
        assertReadingText("周起、滕元晏掌试卷封印", also: "负责封卷与阅读试卷评定等第", in: app)
        assertReadingText("再送官员覆考", also: "殿试", in: app)
        shot("v348-exams", app)
    }

    @MainActor func testV348PalaceLaborLinksToWangZeng() {
        let app = openSearchEvent("昭应宫三伏土工奉诏暂停", id: "v348_labor")
        openEventGuide("v348_obj_work", title: "玉清昭应宫的工地与王曾五议", in: app)
        assertReadingText("王曾为知制诰", also: "三伏期间的土作", in: app)
        assertReadingText("禁军按月更代", also: "厢军至冬休息", in: app)
        shot("v348-work", app)
        let person = app.buttons["explore_v348_wang_zeng"]
        revealAboveTabBar(person, in: app)
        person.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 6))
        XCTAssertEqual(name.label, "王曾")
        shot("v348-wang-zeng", app)
    }

    @MainActor func testV348SteleFromRitesShowsProvenanceAndAuthor() {
        let app = openSearchEvent("泰安封禅台立《大宋封祀坛颂》碑", id: "v348_stele")
        openEventGuide("v348_obj_stele", title: "大宋封祀坛颂碑", in: app)
        assertReadingText("1972年迁入岱庙", also: "泰安城东南封禅台旧址", in: app)
        assertReadingText("王旦奉敕撰文", also: "封禅大礼使", in: app)
        shot("v348-stele", app)
    }

    @MainActor func testV347OathsShowSeparateDatesAndBoundaryRules() {
        let app = openSearchEvent("李继昌奉宋誓书赴辽", id: "v347_song_oath")
        XCTAssertTrue(app.staticTexts["景德元年十二月七日丙戌（1005）"].exists)
        openEventGuide("v347_obj_oaths", title: "澶渊之盟的两份誓书", in: app)
        assertReadingText("十二月七日丙戌", also: "同月十二日辛卯", in: app)
        assertReadingText("银十万两、绢二十万匹", also: "雄州交割", in: app)
        shot("v347-oaths", app)
        assertReadingText("旧城可修、旧壕可疏", also: "勿骚扰耕作", in: app)
        shot("v347-boundary", app)
    }

    @MainActor func testV347SongAndLiaoEnvoyReadingConnectsFromWangdu() {
        let app = openSearchEvent("王继忠在望都行营对辽接战后被俘", id: "v346_wangdu")
        openEventGuide("v347_obj_negotiation", title: "从王继忠来信到李继昌持书出使", in: app)
        assertReadingText("借石普通递议和信息", also: "天雄军", in: app)
        assertReadingText("辽方提出关南旧地", also: "第二次赴辽营", in: app)
        shot("v347-negotiation", app)
    }

    @MainActor func testV347CampaignPlacesCrossingAfterTalksBegan() {
        let app = openSearchEvent("真宗到澶州渡河", id: "v347_bridge")
        openEventGuide("v347_obj_campaign", title: "真宗如何从开封到澶州北城", in: app)
        assertReadingText("经过浮桥到北城", also: "高琼、寇准", in: app)
        assertReadingText("萧挞凛中弩前", also: "已选曹利用出使", in: app)
        shot("v347-campaign", app)
    }

    @MainActor func testV347GranariesExplainPurchaseAndSaleAfterReturnToFarming() {
        let app = openSearchEvent("宋设置景德常平仓", id: "v347_granary")
        openEventGuide("v347_obj_granaries", title: "河北归农与景德常平仓", in: app)
        assertReadingText("按户口留部分上供钱作本", also: "粮贵时减价出卖", in: app)
        assertReadingText("三司不得随意动用", also: "排除了缘边", in: app)
        shot("v347-granaries", app)
    }

    @MainActor func testV347StarReadingSeparatesRecordedSightAndModernImage() {
        let app = openSearchEvent("宋司天官上奏周伯星", id: "v347_star_report")
        openEventGuide("v347_obj_sky", title: "宋人记录的周伯星与 SN 1006", in: app)
        XCTAssertTrue(app.images["artifactImage"].exists)
        shot("v347-star", app)
        assertReadingText("四月戊寅", also: "五月朔记录司天上奏", in: app)
        assertReadingText("2013年公布", also: "不同能量的信号", in: app)
        assertReadingText("图像已缩放", also: "NASA/CXC/Middlebury College/F.Winkler", in: app)
        shot("v347-star-credit", app)
    }

    @MainActor func testV347DemingReadingDistinguishesSongAndLiaoInvestiture() {
        let app = openSearchEvent("宋授李德明定难军节度使", id: "v347_deming_song")
        openEventGuide("v347_obj_west", title: "李继迁死后，宋辽如何与李德明来往", in: app)
        assertReadingText("辽纪统和二十一年五月已记告丧", also: "次年另记遣使封李德明", in: app)
        assertReadingText("1006年春夏往来公文", also: "十月授定难军节度使及西平王", in: app)
        shot("v347-deming", app)
        let deming = app.buttons["explore_v347_li_deming"]
        revealAboveTabBar(deming, in: app)
        deming.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 6))
        XCTAssertEqual(app.staticTexts["personName"].label, "李德明")
        let relationships = app.buttons["category_relationships"]
        revealAboveTabBar(relationships, in: app)
        relationships.tap()
        let father = app.buttons["parent_v339_li_jiqian"]
        revealAboveTabBar(father, in: app)
        XCTAssertTrue(father.label.contains("父亲"))
        let children = app.buttons["allChildren"]
        revealAboveTabBar(children, in: app)
        shot("v347-li-lineage", app)
        children.tap()
        XCTAssertTrue(app.staticTexts["李元昊"].waitForExistence(timeout: 6))
    }

    @MainActor func testV346LingzhouReadingSeparatesFortressesFallAndReporting() {
        let app = openSearchEvent("李继迁攻陷灵州，知州裴济身死", id: "v346_lingzhou")
        XCTAssertTrue(app.staticTexts["咸平五年三月丁酉（《宋史》）（1002）"].exists)
        openEventGuide("v346_obj_west", title: "从清远军失守到灵州城陷", in: app)
        assertReadingText("1001年李继迁先围清远军", also: "青冈寨守军", in: app)
        assertReadingText("1002年李继迁攻陷灵州", also: "裴济曾整合外围八镇", in: app)
        shot("v346-lingzhou", app)
    }

    @MainActor func testV346MarketReadingSeparatesOpeningClosureAndTradingAtFuzhou() {
        let app = openSearchEvent("宋罢雄州榷场", id: "v346_market_close")
        XCTAssertTrue(app.staticTexts["咸平六年五月丙申（1003）"].exists)
        openEventGuide("v346_obj_trade", title: "雄州榷场为何一度重开，又在次年停办", in: app)
        assertReadingText("辽新城都监种坚来文", also: "在四月准雄州复市", in: app)
        assertReadingText("五月诏罢雄州榷场", also: "唐龙镇居民到府州互市", in: app)
        shot("v346-market", app)
    }

    @MainActor func testV346WangReadingLinksPosthumousOfficeWithCaptivity() {
        let app = openSearchEvent("宋廷依战报追赠王继忠", id: "v346_wang_posthumous")
        openEventGuide("v346_obj_wangdu", title: "望都陷敌后，宋廷为何追赠王继忠", in: app)
        assertReadingText("以王继忠已经阵亡处置", also: "被俘后受萧太后授职", in: app)
        assertReadingText("宋方后来收到王继忠传来的通和消息", also: "1004年传达和议", in: app)
        shot("v346-wangdu", app)
    }

    @MainActor func testV346JailReadingPreservesBothDatesAndReviewProcedure() {
        let app = openSearchEvent("王禹偁建议置病囚院", id: "v346_sick")
        openEventGuide("v346_obj_jail", title: "困病的囚人，州县怎样安排", in: app)
        assertReadingText("把这一条系在1001年", also: "1000年四月已置病囚院", in: app)
        assertReadingText("长吏与佐职官同录问", also: "复核案情与囚供", in: app)
        shot("v346-jail", app)
    }

    @MainActor func testV346SchoolReadingDistinguishesTestsAndPrefecturalMaps() {
        let app = openSearchEvent("宋廷殿试糊名校卷", id: "v346_examination")
        openEventGuide("v346_obj_books", title: "从九经赐书到糊名校卷", in: app)
        assertReadingText("陈恕知贡举", also: "王曾又得甲科", in: app)
        assertReadingText("建议闰年图由职方收存", also: "每十年画全路图", in: app)
        shot("v346-books", app)
    }

    @MainActor func testV346QinTourOpensSongSteleAndPhotoCredit() {
        let app = openSearchEvent("泰山封禅与东方巡行", id: "v48q_fengshan")
        openEventGuide("v346_obj_stele", title: "北宋重刻峄山刻石", in: app)
        XCTAssertTrue(app.images["artifactImage"].exists)
        shot("v346-stele", app)
        assertReadingText("993年郑文宝", also: "宋代新刻石面", in: app)
        assertReadingText("摄影 Kcx36", also: "CC BY-SA 4.0", in: app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let license = app.buttons["source_v346_stele_license"]
        revealAboveTabBar(license, in: app)
        shot("v346-stele-license", app)
    }

    @MainActor func testV345DynastyContentsSearchAndOpenCoinReading() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 8))
        contents.tap()
        let search = app.textFields["dynastyContentsSearch"]
        XCTAssertTrue(search.waitForExistence(timeout: 8))
        shot("v345-directory", app)
        search.tap()
        search.typeText("qzxq")
        XCTAssertTrue(app.staticTexts["没有匹配的章节"].exists)
        app.buttons["清除搜索"].tap()
        search.typeText("999")
        let border = app.buttons["dynastyChapter_slxj-xianping-archives-and-northern-front-998-1000"]
        XCTAssertTrue(border.waitForExistence(timeout: 5))
        app.buttons["清除搜索"].tap()
        search.typeText("咸平元宝")
        let chapter = app.buttons["dynastyChapter_slxj-xianping-relief-and-money-998-1000"]
        XCTAssertTrue(chapter.waitForExistence(timeout: 5))
        XCTAssertTrue(chapter.isHittable)
        XCTAssertFalse(border.exists)
        shot("v345-filter", app)
        chapter.tap()
        XCTAssertTrue(search.waitForNonExistence(timeout: 8))
        let reading = app.buttons["dynastyReading_v345_obj_coin"]
        revealAboveTabBar(reading, in: app)
        shot("v345-chapter", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["咸平元宝"].waitForExistence(timeout: 8))
        assertReadingText("購錢000601N000000000", also: "背面无文", in: app)
        shot("v345-coin", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v345_coin_catalog"]
        revealAboveTabBar(museum, in: app)
        XCTAssertTrue(museum.isHittable)
        shot("v345-museum", app)
    }

    @MainActor func testV345FrontierReadingDistinguishesSongAndLiaoAccounts() {
        let app = openSearchEvent("宋纪记康保裔在河间方向战没", id: "v345_peicun")
        openEventGuide("v345_obj_border", title: "真宗北行与瀛州交战：宋辽史书如何互读", in: app)
        assertReadingText("康昭裔、宋顺", also: "康保裔力战而死", in: app)
        assertReadingText("李沆受命留守东京", also: "河北受焚掠户", in: app)
        shot("v345-frontier", app)
    }

    @MainActor func testV345MutinyReadingKeepsBothDatesAndResidents() {
        let app = openSearchEvent("雷有终等攻下成都", id: "v345_chengdu")
        openEventGuide("v345_obj_shu", title: "益州军变：从驻军积怨到成都再次攻守", in: app)
        assertReadingText("九月甲午", also: "十月甲辰朔", in: app)
        assertReadingText("破城后有杀戮", also: "李继昌安置妇女幼儿", in: app)
        shot("v345-chengdu", app)
    }

    @MainActor func testV345ReliefReadingDistinguishesGatheringAndSaltRules() {
        let app = openSearchEvent("宋准江浙饥民入城池渔采", id: "v345_fish")
        openEventGuide("v345_obj_relief", title: "饥民进城渔采，杭州为何暂宽盐禁", in: app)
        assertReadingText("咸平二年闰三月", also: "城池等水域渔采", in: app)
        assertReadingText("私卖盐自给", also: "到秋成再恢复常法", in: app)
        shot("v345-relief", app)
    }

    @MainActor func testV345ArchiveReadingSeparatesNewWorkAndRevision() {
        let app = openSearchEvent("钱若水等进《太宗实录》八十卷", id: "v345_taizong_record")
        openEventGuide("v345_obj_archive", title: "太宗实录刚修成，太祖实录为何要重修", in: app)
        assertReadingText("次年八月书成八十卷", also: "杨亿参加起草", in: app)
        assertReadingText("吕端、钱若水主持", also: "二年六月进呈修订本", in: app)
        shot("v345-archives", app)
    }

    @MainActor func testV344DynastyGuideOpensTheRubbingAndMuseumCredits() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-zhidao-accession-and-rubbings-995-997"]
        reach(chapter, in: app, attempts: 56)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v344_obj_rubbing"]
        revealAboveTabBar(reading, in: app)
        shot("v344-rubbing-entry", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["宋拓至道御书法帖"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.images["artifactImage"].exists)
        shot("v344-rubbing", app)
        assertReadingText("故帖000011N000000000", also: "晋平公问叔向", in: app)
        assertReadingText("國立故宮博物院", also: "CC BY 4.0", in: app)
        shot("v344-rubbing-credit", app)
    }

    @MainActor func testV343UprisingPlacesAndAttributedSloganRemainDistinct() {
        let app = openSearchEvent("王小波在川西聚众起事", id: "v343_start")
        openEventGuide("v343_obj_markets", title: "川峡的布帛、铁钱与均贫富诉求", in: app)
        assertReadingText("青城县民", also: "写青神", in: app)
        shot("v343-markets", app)
    }

    @MainActor func testV343ChengduRecaptureKeepsTheLaterRiverCampaignVisible() {
        let app = openSearchEvent("王继恩率宋军再入成都", id: "v343_chengdu_out")
        openEventGuide("v343_obj_chengdu", title: "成都两次易手之间发生了什么", in: app)
        assertReadingText("994年五月宋军再入成都", also: "西津口", in: app)
        shot("v343-chengdu", app)
    }

    @MainActor func testV343RiceReadingExplainsWhyTheSeedChanged() {
        let app = openSearchEvent("何承矩受命主持河北缘边屯田", id: "v343_rice")
        openEventGuide("v343_obj_relief", title: "旱灾、水患和救济怎样进奏到开封", in: app)
        assertReadingText("晚熟稻遇早霜失收", also: "江东早稻", in: app)
        shot("v343-relief", app)
    }

    @MainActor func testV343GoryeoReadingSeparatesNegotiationAndConstruction() {
        let app = openSearchEvent("辽攻破蓬山", id: "v343_pongsan")
        openEventGuide("v343_obj_liao", title: "萧逊宁与徐熙议和以后怎么筑城", in: app)
        assertReadingText("萧恒德字逊宁", also: "高丽记事称他萧逊宁", in: app)
        assertReadingText("长兴、归化二镇", also: "995年再筑安义、兴化", in: app)
        shot("v343-goryeo", app)
    }

    @MainActor func testV343IronCoinLinksToTheMuseumCatalogue() {
        let app = openSearchEvent("李顺入成都", id: "v343_chengdu_in")
        openEventGuide("v343_obj_iron", title: "应运通宝铁钱", in: app)
        assertReadingText("馆藏这枚铁钱重3.7克", also: "钱文为隶书", in: app)
        assertReadingText("上海博物馆另藏应运元宝", also: "钱种也应逐件对照", in: app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v343_coin"]
        revealAboveTabBar(museum, in: app)
        XCTAssertTrue(museum.label.contains("中国国家博物馆"))
        shot("v343-iron-source", app)
    }

    @MainActor func testV343ZhangYongLongReadComparesLocalCoinRates() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("张咏")
        let person = app.buttons["search_person_v343_zhang_yong"]
        guard person.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示北宋张咏") }
        person.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["利州、绵州、益州的钱价为什么不同"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("利州、绵州、益州各为一当五", also: "按旬核价", in: app)
        shot("v343-zhang", app)
    }

    @MainActor func testV343DynastyGuideOpensTheTongwanRuinsAndCredits() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-chunhua-border-settlements-993-994"]
        reach(chapter, in: app, attempts: 48)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v343_obj_site"]
        revealAboveTabBar(reading, in: app)
        shot("v343-site-entry", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["统万城遗址"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.images["artifactImage"].exists)
        shot("v343-site", app)
        assertReadingText("西门一带夯土遗存", also: "发掘平面为准", in: app)
        assertReadingText("鲍向阳摄", also: "CC BY-SA 3.0", in: app)
        shot("v343-site-credit", app)
    }

    @MainActor func testV342AppellateReviewKeepsTheCourtAndTheAccusationDistinct() {
        let app = openSearchEvent("宋置审刑院", id: "v342_audit_yard")
        openEventGuide("v342_obj_justice", title: "地方大案怎样复核，百姓怎样上诉", in: app)
        assertReadingText("将设院系在八月", also: "处分在九月", in: app)
        shot("v342-justice", app)
    }

    @MainActor func testV342EverNormalWarehousesExplainHowGrainMovedBothWays() {
        let app = openSearchEvent("宋在京城四门置场买粮", id: "v342_ever_normal")
        openEventGuide("v342_obj_prices", title: "从灾年减价卖粮到京城常平仓", in: app)
        assertReadingText("990年京师谷价高", also: "较低价格分售", in: app)
        assertReadingText("992年京畿收成好", also: "京城四门设场", in: app)
        shot("v342-grain", app)
    }

    @MainActor func testV342XiaReadingDistinguishesNamesAndTitles() {
        let app = openSearchEvent("辽纪载李继捧来附", id: "v342_liao_submission")
        openEventGuide("v342_obj_two_li", title: "银夏两位李氏为何都受宋辽授职", in: app)
        assertReadingText("赐名赵保吉", also: "夏国王", in: app)
        assertReadingText("宋赐名赵保忠", also: "辽封西平王", in: app)
        shot("v342-xia", app)
    }

    @MainActor func testV342YuanxiReadingShowsThePosthumousTitleAndCanceledCeremony() {
        let app = openSearchEvent("许王赵元僖病卒", id: "v342_yuanxi_death")
        openEventGuide("v342_obj_succession", title: "许王赵元僖生前、死后各有什么名号", in: app)
        assertReadingText("请立许王为皇太子", also: "奏请者相继被降职", in: app)
        assertReadingText("太宗追赠皇太子", also: "停赠册仪式", in: app)
        shot("v342-yuanxi", app)
    }

    @MainActor func testV342CalligraphyReadingDistinguishesCompilationAndTheLaterEdition() {
        let app = openSearchEvent("宋命王著编次摹刻", id: "v342_ge_tie")
        openEventGuide("v342_obj_copy", title: "淳化阁帖怎样从宫中墨迹传到今天", in: app)
        assertReadingText("992年太宗命翰林侍书王著", also: "合为十卷", in: app)
        assertReadingText("1185年", also: "南宋", in: app)
        shot("v342-copy", app)
    }

    @MainActor func testV342DynastyGuideOpensTheMuseumCoinAndCredits() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-chunhua-palace-money-and-print-990-992"]
        reach(chapter, in: app, attempts: 48)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v342_obj_coin"]
        revealAboveTabBar(reading, in: app)
        shot("v342-coin-entry", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["淳化元宝"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.images["artifactImage"].exists)
        shot("v342-coin", app)
        assertReadingText("购钱000484N000000000", also: "淳、化、元、宝", in: app)
        assertReadingText("國立故宮博物院", also: "CC BY 4.0", in: app)
        shot("v342-coin-credit", app)
    }

    @MainActor func testV341DingzhouReadingShowsBothBattlesAndTheirDating() {
        let app = openSearchEvent("定州唐河交战", id: "v341_tang_988")
        openEventGuide("v341_obj_dingzhou", title: "定州一带为什么会有两次唐河战事", in: app)
        assertReadingText("988年十一月", also: "袁继忠", in: app)
        assertReadingText("989年威虏军缺粮", also: "李继隆本传放在冬季", in: app)
        shot("v341-dingzhou", app)
    }

    @MainActor func testV341GrainExchangeDistinguishesTheTwoDeliveryLocations() {
        let app = openSearchEvent("宋设开封折中仓", id: "v341_exchange_capital")
        openEventGuide("v341_obj_grain", title: "商人在哪里交粮，去哪里兑茶盐", in: app)
        assertReadingText("送刍粮到边塞", also: "到京师取钱", in: app)
        assertReadingText("开封纳粟", also: "因旱停止", in: app)
        shot("v341-grain", app)
    }

    @MainActor func testV341XiaMarriageRetainsBothLiaoEntries() {
        let app = openSearchEvent("辽纪再载义成公主", id: "v341_ji_marriage")
        openEventGuide("v341_obj_xia", title: "李继捧返回夏州以后，宋辽各怎么做", in: app)
        assertReadingText("统和四年十二月", also: "统和七年三月", in: app)
        shot("v341-xia", app)
    }

    @MainActor func testV341RelocationSeparatesReturnFromForcedMigration() {
        let app = openSearchEvent("辽破易州", id: "v341_yizhou")
        openEventGuide("v341_obj_relief", title: "战后修城，为什么还要给复与开市", in: app)
        assertReadingText("迁往燕京", also: "八百名降人还籍", in: app)
        shot("v341-relief", app)
    }

    @MainActor func testV341WangYuchengLongReadExplainsTheDefenseMemorial() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("王禹偁")
        let person = app.buttons["search_person_v341_wang_yucheng"]
        guard person.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示王禹偁") }
        person.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["御戎十策怎样分内外"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("外部合兵", also: "内部省官费", in: app)
        shot("v341-wang", app)
    }

    @MainActor func testV341DynastyTowerPhotoDistinguishesTheTwoStructures() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-duangong-court-library-and-pagoda-988-989"]
        reach(chapter, in: app, attempts: 42)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v341_obj_tower"]
        revealAboveTabBar(reading, in: app)
        shot("v341-tower-entry", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["开封祐国寺塔"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.images["artifactImage"].exists)
        shot("v341-tower", app)
        assertReadingText("开宝寺舍利塔在端拱二年八月完工", also: "木塔", in: app)
        assertReadingText("现存塔始建于1049年", also: "八角十三层", in: app)
        assertReadingText("Gary Todd", also: "CC0 1.0", in: app)
        shot("v341-tower-credit", app)
    }

    @MainActor func testV340EasternAdvanceKeepsTheTwoRetreatsDistinct() {
        let app = openSearchEvent("宋东路军败于岐沟关", id: "v340_defeat")
        openEventGuide("v340_obj_qigou", title: "从涿州到岐沟关，粮道如何影响战局", in: app)
        assertReadingText("第一次撤往雄州", also: "再进与再退", in: app)
        shot("v340-qigou", app)
    }

    @MainActor func testV340ChenValleyPreservesTheSongAndLiaoMonths() {
        let app = openSearchEvent("陈家谷未得接应", id: "v340_chen_battle")
        openEventGuide("v340_obj_chen", title: "陈家谷的接应为何落空", in: app)
        assertReadingText("雍熙三年八月", also: "统和四年七月", in: app)
        shot("v340-chen", app)
    }

    @MainActor func testV340YangYanzhaoLongReadDistinguishesHisBrother() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杨延昭")
        let person = app.buttons["search_person_v340_yang_yanzhao"]
        guard person.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示杨延昭") }
        person.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["父子在986年的经历"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("臂中流矢", also: "同军死者有杨延玉", in: app)
        shot("v340-yanzhao", app)
    }

    @MainActor func testV340ReliefReadingConnectsTransportWorkersAndDisplacedHouseholds() {
        let app = openSearchEvent("运粮未归人户", id: "v340_relief")
        openEventGuide("v340_obj_households", title: "战事怎样改变民户的账和居所", in: app)
        assertReadingText("运粮而未归的民户免役二年", also: "给粟三石", in: app)
        assertReadingText("河南府、许、汝", also: "收割", in: app)
        shot("v340-households", app)
    }

    @MainActor func testV340ShuowenDistinguishesTheFirstPrintingFromTheSurvivingEdition() {
        let app = openSearchEvent("徐铉等进新定", id: "v340_shuowen_print")
        openEventGuide("v340_obj_shuowen", title: "宋刻元修本《说文解字》", in: app)
        assertReadingText("后来在元代修补", also: "丁晏跋", in: app)
        shot("v340-shuowen", app)
    }

    @MainActor func testV340DynastyChapterOpensTheLinzhouSiteAboveTheTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-yongxi-residents-and-books-986"]
        reach(chapter, in: app, attempts: 40)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v340_obj_site"]
        revealAboveTabBar(reading, in: app)
        shot("v340-linzhou-entry", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["麟州故城"].waitForExistence(timeout: 8))
        assertReadingText("第六批全国重点文物保护单位", also: "唐至明", in: app)
        shot("v340-linzhou", app)
    }

    @MainActor func testV339ChengtianTitleAndEarlierRegencyRemainDistinct() {
        let app = openSearchEvent("辽尊萧绰为承天皇太后", id: "v339_tonghe")
        XCTAssertTrue(app.staticTexts["统和元年六月甲午（983）"].waitForExistence(timeout: 5))
        openEventGuide("v339_obj_liao", title: "萧绰获承天尊号后，怎样参与日常政务", in: app)
        assertReadingText("982年九月萧绰已奉遗诏摄政", also: "六月尊承天皇太后，同日改元统和", in: app)
        shot("v339-chengtian", app)
    }

    @MainActor func testV339DijinzeReadingShowsTheReportMonthAndAlternateYear() {
        let app = openSearchEvent("尹宪、曹光实攻地斤泽", id: "v339_chize")
        openEventGuide("v339_obj_silver", title: "夏州献地之后，银州为何仍有争夺", in: app)
        assertReadingText("雍熙元年九月", also: "十月是文书奏达时间", in: app)
        assertReadingText("《长编》把此事系于雍熙元年九月", also: "则系于太平兴国八年", in: app)
        shot("v339-dijinze", app)
    }

    @MainActor func testV339GaochangRouteRetainsBothReturnYears() {
        let app = openSearchEvent("王延德等自高昌返抵开封", id: "v339_envoy_returns")
        openEventGuide("v339_obj_journey", title: "从开封经夏州到高昌和北庭", in: app)
        assertReadingText("雍熙元年（984）", also: "雍熙二年（985）", in: app)
        shot("v339-gaochang-route", app)
    }

    @MainActor func testV339PrinceArticleDistinguishesTheOrderFromHisResidence() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("赵元佐")
        let result = app.buttons["search_person_v339_zhao_yuanzuo"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示赵元佐") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["重阳宴以后，为何先去均州又回来"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("诏送均州", also: "幽居南宫", in: app)
        shot("v339-prince", app)
    }

    @MainActor func testV339SongSaltReadingShowsBothMeansOfCollection() {
        let app = openSearchEvent("江南盐法并用官配与商贩", id: "v339_salt_dual")
        openEventGuide("v339_obj_supply", title: "铸钱、盐价和仓粮怎样进入民户账本", in: app)
        assertReadingText("官配随税收价", also: "商贩纳算", in: app)
        shot("v339-salt", app)
    }

    @MainActor func testV339YulanDistinguishesCompilationFromTheSurvivingEdition() {
        let app = openSearchEvent("宋令史馆每日进《太平总类》三卷", id: "v339_yulan_daily")
        openEventGuide("v339_obj_yulan", title: "庆元本《太平御览》", in: app)
        assertReadingText("南宋庆元刊本", also: "北宋开封史馆呈进的写本", in: app)
        assertReadingText("江户初期补写", also: "第二十八册", in: app)
        shot("v339-yulan", app)
    }

    @MainActor func testV339DynastyReadingOpensGaochangPhotoAboveTheTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-xiazhou-and-gaochang-983-985"]
        reach(chapter, in: app, attempts: 40)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v339_obj_site"]
        revealAboveTabBar(reading, in: app)
        shot("v339-gaochang-entry", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["高昌故城"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.images["artifactImage"].exists)
        shot("v339-gaochang", app)
        assertReadingText("David Stanley", also: "CC BY 2.0", in: app)
        shot("v339-gaochang-credit", app)
    }

    @MainActor func testV338YanmenAndWaqiaoAreSeparateFronts() {
        let app = openSearchEvent("潘美报雁门迎击", id: "v338_yanmen")
        openEventGuide("v338_obj_north", title: "太原以后，宋辽为何在两条边线交战", in: app)
        assertReadingText("杨业从西陉迂回", also: "所记兵数亦有差异", in: app)
        assertReadingText("围瓦桥关", also: "三月雁门一战在河东北部", in: app)
        shot("v338-two-fronts", app)
    }

    @MainActor func testV338JiaozhouReadingComparesReportsAcrossTheBorder() {
        let app = openSearchEvent("侯仁宝战死", id: "v338_south_retreat")
        openEventGuide("v338_obj_south", title: "宋军南下交州，为何从报捷转为撤军", in: app)
        assertReadingText("《大越史记全书》", also: "侯仁宝被擒斩", in: app)
        shot("v338-jiaozhou", app)
    }

    @MainActor func testV338LiaoSuccessionShowsAccessionAndRegencySequence() {
        let app = openSearchEvent("耶律隆绪在景宗柩前即位", id: "v55_reign_s_liao_shengzong_a")
        XCTAssertTrue(app.staticTexts["乾亨四年九月癸丑（982）"].waitForExistence(timeout: 5))
        openEventGuide("v338_obj_liao", title: "十二岁的辽圣宗何时即位，萧绰何时临政", in: app)
        assertReadingText("九月壬子为景宗崩日", also: "次日癸丑", in: app)
        assertReadingText("十月朔圣宗始临朝", also: "辛酉尊萧绰为皇太后", in: app)
        shot("v338-liao-succession", app)
    }

    @MainActor func testV338SichuanCopperOrderRetainsItsGeographicLimit() {
        let app = openSearchEvent("宋罢两川、峡路输租和榷利征铜", id: "v338_sichuan")
        openEventGuide("v338_obj_currency", title: "铜钱从税单里消失以后，川峡人用什么纳租", in: app)
        assertReadingText("两川及峡路租与榷利不再征铜", also: "撤当地的官酿售酒办法", in: app)
        shot("v338-sichuan-currency", app)
    }

    @MainActor func testV338QinPrinceBiographyShowsTheAccusationAndTransferAsDistinct() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("赵廷美")
        let result = app.buttons["search_person_v338_zhao_tingmei"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示赵廷美") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["罢开封府、就任西京与审案"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("982年三月", also: "另查卢多逊", in: app)
        shot("v338-qin-prince", app)
    }

    @MainActor func testV338CourtRubbingDistinguishesTheTwoEditions() {
        let app = openSearchEvent("宋任王著为翰林侍书", id: "v338_calligrapher")
        openEventGuide("v338_obj_rubbing", title: "修内司本《淳化阁帖》", in: app)
        XCTAssertTrue(app.staticTexts["典籍文书"].exists)
        assertReadingText("淳熙十二年（1185）", also: "00703", in: app)
        shot("v338-rubbing", app)
    }

    @MainActor func testV338DynastyReadingOpensXinliAboveTheTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-northern-border-after-taiyuan-980-982"]
        reach(chapter, in: app, attempts: 39)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v338_obj_xinli"]
        revealAboveTabBar(reading, in: app)
        shot("v338-xinli-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["新立辽代建筑遗址"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["建筑与纪念"].exists)
        assertReadingText("四周廊院围合", also: "排水通道", in: app)
        shot("v338-xinli", app)
    }

    @MainActor func testV337CoastalSubmissionsKeepTheirSeparateDates() {
        let app = openSearchEvent("陈洪进奉表献泉漳两州", id: "v337_chen_submit")
        openEventGuide("v337_obj_ports", title: "陈洪进和钱弘俶为何先后来到开封", in: app)
        assertReadingText("四月二十五日陈洪进奉表献漳、泉", also: "五月初一钱弘俶献所管十三州", in: app)
        shot("v337-coastal-submissions", app)
    }

    @MainActor func testV337CoastalTaxReliefShowsBothOrders() {
        let app = openSearchEvent("宋赦两浙并给复一年", id: "v54_e10")
        openEventGuide("v337_obj_subjects", title: "纳土诏书到了沿海各州，谁还要交税", in: app)
        assertReadingText("赦漳泉并给复一年", also: "又赦两浙各州并给复一年", in: app)
        shot("v337-coastal-taxes", app)
    }

    @MainActor func testV337NorthernHanPetitionPrecedesTheRulersSurrender() {
        let app = openSearchEvent("刘继元夜遣李勋递降表", id: "v337_petition")
        XCTAssertTrue(app.staticTexts["太平兴国四年五月5日（979）"].waitForExistence(timeout: 5))
        openEventGuide("v337_obj_gate", title: "刘继元夜里奉表，何时亲自出降", in: app)
        assertReadingText("五月初五癸未", also: "初六甲申，刘继元才率官属素服出见", in: app)
        shot("v337-northern-han", app)
    }

    @MainActor func testV337ReliefArmyReadingRetainsBothPlaceNames() {
        let app = openSearchEvent("宋辽在太原援路交战", id: "v337_baima")
        openEventGuide("v337_obj_taiyuan", title: "围晋阳之外，宋军为什么先盯住石岭关", in: app)
        assertReadingText("白马岭", also: "石岭关南是否指", in: app)
        shot("v337-relief-army", app)
    }

    @MainActor func testV337GaoliangRiverShowsTheDefeatAfterTaiyuan() {
        let app = openSearchEvent("高梁河之战", id: "v55_m01")
        XCTAssertTrue(app.staticTexts["太平兴国四年七月6日（979）"].waitForExistence(timeout: 5))
        openEventGuide("v337_obj_yan", title: "太原归宋后，宋军为何退离幽州", in: app)
        assertReadingText("七月初六宋辽于高梁河交战", also: "《宋史》明载败绩", in: app)
        shot("v337-gaoliang-river", app)
    }

    @MainActor func testV337YangYeBiographyPresentsTheConflictingAccounts() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杨业")
        let result = app.buttons["search_person_v337_yang_ye"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示杨业") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["劝降还是在城内坚持，各书怎样说"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("杨业劝刘继元出降以护居民", also: "仍战，又经劝召才释甲", in: app)
        shot("v337-yang-ye", app)
    }

    @MainActor func testV337DynastyReadingOpensJinyangAboveTheTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-northern-han-fall-and-jinyang-979"]
        reach(chapter, in: app, attempts: 36)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v337_obj_jinyang"]
        revealAboveTabBar(reading, in: app)
        shot("v337-jinyang-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["晋阳古城二号建筑基址"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["建筑与纪念"].exists)
        assertReadingText("今太原晋源区", also: "榆次新并州不能混用", in: app)
        shot("v337-jinyang", app)
    }

    @MainActor func testV336LandRegistersShowImplementationAndCancellation() {
        let app = openSearchEvent("潘佑请清土地", id: "v336_field")
        openEventGuide("v336_obj_farm", title: "潘佑的田籍和牛籍为什么办不下去", in: app)
        assertReadingText("州县吏胥借机牟利", also: "李煜随即停止", in: app)
        shot("v336-land-registers", app)
    }

    @MainActor func testV336BridgeReadingSeparatesShipaikouFromCaishi() {
        let app = openSearchEvent("采石浮梁由石牌移置", id: "v336_bridge_set")
        openEventGuide("v336_obj_bridge", title: "采石浮梁从哪里来", in: app)
        assertReadingText("石牌是试桥处", also: "采石是成桥渡军处", in: app)
        shot("v336-bridge", app)
    }

    @MainActor func testV336ReliefArmyReadingKeepsDisputedLocations() {
        let app = openSearchEvent("上江援军失利", id: "v336_wan")
        openEventGuide("v336_obj_encircle", title: "围攻与救援怎样在长江上交错", in: app)
        assertReadingText("取皖口为擒朱令赟的地点", also: "小孤山", in: app)
        shot("v336-relief-army", app)
    }

    @MainActor func testV336JinlingSurrenderPreservesTheCalendarRollover() {
        let app = openSearchEvent("金陵城陷", id: "v54_reign_fd_nt_yu_b")
        XCTAssertTrue(app.staticTexts["开宝八年十一月27日（976）"].exists)
        openEventGuide("v336_obj_surrender", title: "金陵到底是哪一天受降", in: app)
        assertReadingText("乙未是二十七日", also: "公元976年1月1日", in: app)
        shot("v336-jinling", app)
    }

    @MainActor func testV336JiangzhouReadingConnectsRestitutionWithContinuedFighting() {
        let app = openSearchEvent("江州破城后曹翰部屠掠", id: "v336_massacre")
        openEventGuide("v336_obj_civic", title: "金陵赈饥与江州屠城怎样同读", in: app)
        assertReadingText("七岁以上以绢赎还", also: "七岁以下径行放还", in: app)
        assertReadingText("张霁执法", also: "禁杀诏没能及时抵达", in: app)
        shot("v336-jiangzhou", app)
    }

    @MainActor func testV336XuXuanBiographyConnectsItsDiplomaticMissions() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("徐铉")
        let result = app.buttons["search_person_v336_xu_xuan"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示徐铉") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["金陵围急，两次入宋求什么"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("他和周惟简奉命赴开封", also: "两次请缓均没有改变宋军部署", in: app)
        shot("v336-xu-xuan", app)
    }

    @MainActor func testV336DynastyReadingOpensTheMuseumManuscriptAboveTheTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-nantang-capital-last-days-975-976"]
        reach(chapter, in: app, attempts: 34)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v336_obj_letter"]
        revealAboveTabBar(reading, in: app)
        shot("v336-manuscript-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["徐铉书尺牍"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["典籍文书"].exists)
        XCTAssertTrue(app.images["artifactImage"].exists)
        assertReadingText("29.1×44.8厘米", also: "衡州茶陵住户", in: app)
        shot("v336-manuscript", app)
    }

    @MainActor func testV336ChengxinHallLetterShowsMuseumImageAndMaterialCaveat() {
        let app = openSearchEvent("宋使清点金陵藏书", id: "v336_books")
        openEventGuide("v336_obj_paper", title: "蔡襄《澄心堂帖》", in: app)
        XCTAssertTrue(app.staticTexts["典籍文书"].exists)
        XCTAssertTrue(app.images["artifactImage"].exists)
        assertReadingText("此札相传写在澄心堂纸上", also: "厚薄与坚实程度", in: app)
        shot("v336-chengxin-paper", app)
    }

    @MainActor func testV335SichuanHearingLeadsToRestitution() {
        let app = openSearchEvent("宋廷召问王全斌等并议罪", id: "v335_shu_hearing")
        openEventGuide("v335_obj_sichuan", title: "伐蜀将领回京后，官府怎样追问", in: app)
        assertReadingText("退还相关财物的诏书另发", also: "其他军将规定有别", in: app)
        shot("v335-sichuan", app)
    }

    @MainActor func testV335NorthernHanSuccessionLabelsTheDisputedAllegation() {
        let app = openSearchEvent("侯霸荣杀刘继恩，刘继元继位", id: "v54_reign_fd_nh_jien_b")
        XCTAssertTrue(app.staticTexts["乾德六年九月（968）"].exists)
        openEventGuide("v335_obj_succession", title: "北汉六十日内为何再立新君", in: app)
        assertReadingText("郭先使侯行弑的疑说", also: "未能确证", in: app)
        shot("v335-succession", app)
    }

    @MainActor func testV335TaiyuanMigrationSeparatesWarFromAnnexation() {
        let app = openSearchEvent("宋军强迁太原万余户", id: "v335_migrate")
        XCTAssertTrue(app.staticTexts["开宝二年闰五月（969）"].exists)
        openEventGuide("v335_obj_siege", title: "汾水入城后，太原为什么仍能守住", in: app)
        assertReadingText("徙太原民万余家", also: "北汉仍据太原", in: app)
        shot("v335-taiyuan", app)
    }

    @MainActor func testV335HezhouSearchSeparatesCombatAndDispatch() {
        let app = openSearchEvent("贺州捷奏抵开封", id: "v335_he_notice")
        XCTAssertTrue(app.staticTexts["开宝三年十月12日（970）"].exists)
        openEventGuide("v335_obj_march", title: "从贺州到马径，宋军怎样进入岭南", in: app)
        assertReadingText("《长编》在九月叙攻城", also: "十月十二日才到开封", in: app)
        shot("v335-hezhou", app)
    }

    @MainActor func testV335BaitianSurrenderAndGuangzhouReportHaveSeparateDates() {
        let app = openSearchEvent("刘鋹在白田出降", id: "v54_m09")
        XCTAssertTrue(app.staticTexts["开宝四年二月5日（971）"].exists)
        openEventGuide("v335_obj_surrender", title: "刘鋹城外出降后，广州怎样交接", in: app)
        assertReadingText("五日辛未，刘鋹素服出见", also: "二月二十三日，捷报抵开封", in: app)
        shot("v335-baitian", app)
    }

    @MainActor func testV335PortOfficeShowsDualAppointments() {
        let app = openSearchEvent("宋在广州初设市舶司", id: "v335_customs")
        openEventGuide("v335_obj_port", title: "广州为什么在入宋当年设市舶司", in: app)
        assertReadingText("知州潘美、尹崇珂兼市舶使", also: "通判谢玭兼判官", in: app)
        shot("v335-customs", app)
    }

    @MainActor func testV335SouthernHanChapterReachesPalaceAboveTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-southern-han-port-and-palace-970-971"]
        reach(chapter, in: app, attempts: 32)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v335_obj_palace"]
        revealAboveTabBar(reading, in: app)
        shot("v335-palace-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["南汉国二号宫殿基址"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["建筑与纪念"].exists)
        assertReadingText("西汉南越的石构池、曲流石渠", also: "南汉的二号宫殿基址", in: app)
        shot("v335-palace", app)
    }

    @MainActor func testV334XingzhouUsesCivilYearAfterTheLunarBoundary() {
        let app = openSearchEvent("王全斌破兴州诸寨", id: "v334_xingzhou")
        XCTAssertTrue(app.staticTexts["乾德二年十二月（965）"].exists)
        openEventGuide("v334_obj_routes", title: "宋军为什么分凤州、归州两路入蜀", in: app)
        assertReadingText("北路经兴州、三泉进至嘉川", also: "后蜀断栈、毁桥", in: app)
        shot("v334-routes", app)
    }

    @MainActor func testV334MengChangKeepsThePetitionAndSurrenderDatesSeparate() {
        let app = openSearchEvent("孟昶遣使自成都递降表", id: "v334_send_petition")
        XCTAssertTrue(app.staticTexts["乾德三年正月7日（965）"].exists)
        openEventGuide("v334_obj_surrender", title: "孟昶递降表、出城和赴京相隔多久", in: app)
        assertReadingText("正月十九日，孟昶率亲属", also: "升仙桥军门行降礼", in: app)
        shot("v334-surrender", app)
    }

    @MainActor func testV334ChengduMassacreRetainsBothDates() {
        let app = openSearchEvent("宋将于成都夹城杀蜀降兵", id: "v334_massacre")
        openEventGuide("v334_obj_uprising", title: "成都已降，全师雄为什么还能聚兵", in: app)
        assertReadingText("《宋史》本纪将事系二月", also: "《长编》系四月初一", in: app)
        shot("v334-uprising", app)
    }

    @MainActor func testV334GrainMeasuresKeepSeparateReceivingAndIssuingAmounts() {
        let app = openSearchEvent("宋令蜀仓收发均用十升斗", id: "v54_e09")
        openEventGuide("v334_obj_tax", title: "成都仓斗为什么重新定为十升", in: app)
        assertReadingText("官仓收粮斗容十升", also: "出粮斗容八升七合", in: app)
        shot("v334-measures", app)
    }

    @MainActor func testV334JointSignatureLeadsToCountyAdministration() {
        let app = openSearchEvent("通判和长吏共同签发州中文书", id: "v334_joint_sign")
        openEventGuide("v334_obj_officials", title: "新任成都府与州通判怎样分担政务", in: app)
        assertReadingText("在地方公文上与长吏联署", also: "限制通判恃权", in: app)
        shot("v334-officials", app)
    }

    @MainActor func testV334LiHaoBiographyConnectsTheTwoSurrenderPetitions() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李昊")
        let result = app.buttons["search_person_v334_li_hao"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示李昊") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["再起草降表时，成都还能做什么"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("李昊主张封库递表", also: "再由君主本人出见", in: app)
        shot("v334-li-hao", app)
    }

    @MainActor func testV334FiveDynastiesChapterReachesTheStoneFragmentAboveTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 16)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-later-shu-books-and-stone"]
        reach(chapter, in: app, attempts: 29)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v334_obj_fragment"]
        revealAboveTabBar(reading, in: app)
        shot("v334-stone-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["后蜀石经残片"].waitForExistence(timeout: 8))
        assertReadingText("后蜀刻经系于孟昶广政年间", also: "毋昭裔提议刊刻", in: app)
        shot("v334-stone", app)
    }

    @MainActor func testV333SouthernTangTracksBothCapitals() {
        let app = openSearchEvent("李璟迁南都", id: "v333_court_south")
        openEventGuide("v333_obj_capital", title: "李璟去了洪州，李煜为什么留在金陵", in: app)
        assertReadingText("命吴王李从嘉为太子", also: "留监国", in: app)
        assertReadingText("明列七月梓宫归金陵", also: "改名煜", in: app)
        shot("v333-two-capitals", app)
    }

    @MainActor func testV333GaoBiographyShowsBorrowedRoadAndSurrender() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("高继冲")
        let result = app.buttons["search_person_fd_jn_jichong"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示高继冲") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["宋军进城与高氏奉表有什么先后"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("李处耘以轻骑先到江陵北面", also: "入城并占要处", in: app)
        shot("v333-gao", app)
    }

    @MainActor func testV333ZhaoEnvoyUsesTheCivilYearAcrossTheLunarBoundary() {
        let app = openSearchEvent("宋遣赵璲赴潭朗", id: "v333_emissary")
        XCTAssertTrue(app.staticTexts["建隆三年十二月20日（963）"].exists)
        openEventGuide("v333_obj_hunan", title: "从潭州争位到朗州易手，周保权为何两次用兵", in: app)
        assertReadingText("张从富等则阻宋使", also: "拆桥沉船塞路", in: app)
        shot("v333-hunan", app)
    }

    @MainActor func testV333JingnanReturnToFarmingDistinguishesMilitaryOptions() {
        let app = openSearchEvent("荆南军士可领种粮耕牛归农", id: "v333_demobilize")
        openEventGuide("v333_obj_farm", title: "荆湖易手后，谁可以归农", in: app)
        assertReadingText("修葺屋舍", also: "给耕牛和种粮", in: app)
        assertReadingText("选择留军者", also: "复州、郢州为剩员", in: app)
        shot("v333-farm", app)
    }

    @MainActor func testV333LawCodeSeparatesTheStatuteAndFurtherEdicts() {
        let app = openSearchEvent("窦仪等上重定刑统", id: "v333_law_code")
        XCTAssertTrue(app.staticTexts["建隆四年七月29日（963）"].exists)
        openEventGuide("v333_obj_law", title: "从后周刑统到宋刑统，州县怎样用新法书", in: app)
        assertReadingText("重定刑统三十卷", also: "编敕四卷", in: app)
        shot("v333-law", app)
    }

    @MainActor func testV333RitualGuideExplainsTheDatingVariant() {
        let app = openSearchEvent("聂崇义奏进三礼图", id: "v333_ritual_submission")
        openEventGuide("v333_obj_ritual", title: "一幅祭器图怎样从后周议到北宋", in: app)
        assertReadingText("《长编》记建隆二年五月来上", also: "建隆三年四月（962年）表上", in: app)
        shot("v333-ritual", app)
    }

    @MainActor func testV333SongChapterReachesTheNationalLibraryEditionAboveTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 18)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-early-song-jinghu-and-codes-961-963"]
        reach(chapter, in: app, attempts: 26)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v333_obj_book"]
        revealAboveTabBar(reading, in: app)
        shot("v333-edition-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["新定三礼图"].waitForExistence(timeout: 8))
        assertReadingText("1175年镇江府学刻公文纸印本", also: "钱谦益跋", in: app)
        shot("v333-edition", app)
    }

    @MainActor func testV332ShouchunSeparatesSurrenderAndResettlement() {
        let app = openSearchEvent("寿春守军开城受降", id: "v332_shou_surrender")
        XCTAssertTrue(app.staticTexts["显德四年三月21日（957）"].exists)
        openEventGuide("v332_obj_shou", title: "寿春怎样从围城转入安置", in: app)
        assertReadingText("监军周廷构、营田副使孙羽等作表", also: "抬他出城", in: app)
        assertReadingText("允许亲属认领被掠家人", also: "官府出资收赎", in: app)
        shot("v332-shouchun", app)
    }

    @MainActor func testV332SaltSettlementKeepsSupplyAndJurisdictionSeparate() {
        let app = openSearchEvent("后周议定岁给南唐海陵盐", id: "v332_salt_supply")
        openEventGuide("v332_obj_jiang", title: "画江为界以后，周唐还要交割什么", in: app)
        assertReadingText("柴荣未交盐监", also: "改按年给盐三十万斛", in: app)
        shot("v332-salt", app)
    }

    @MainActor func testV332GuannanExplainsWhichCitiesChangedHands() {
        let app = openSearchEvent("后周北取关南", id: "v54_m08")
        openEventGuide("v332_obj_north", title: "关南收回了哪些州关", in: app)
        assertReadingText("《辽史》另并记淤口关", also: "与益津、瓦桥同失", in: app)
        assertReadingText("幽州仍在辽南京道", also: "宋辽之间长期交涉", in: app)
        shot("v332-guannan", app)
    }

    @MainActor func testV332HandoverKeepsTheReignDateAndHanTong() {
        let app = openSearchEvent("陈桥兵变，赵匡胤入开封受禅", id: "v54_p06")
        XCTAssertTrue(app.staticTexts["显德七年正月4日（960）"].exists)
        openEventGuide("v332_obj_handover", title: "陈桥一夜之后，开封怎样换朝", in: app)
        assertReadingText("军校王彦升追杀他", also: "韩通闻变回第", in: app)
        shot("v332-handover", app)
    }

    @MainActor func testV332YangzhouReliefLinksFromEventToReading() {
        let app = openSearchEvent("扬州城破后赈米", id: "v332_yang_relief")
        openEventGuide("v332_obj_towns", title: "宋初为什么先打泽潞，再打扬州", in: app)
        assertReadingText("给城中居民米粮", also: "遣还被迫从军者", in: app)
        shot("v332-yangzhou", app)
    }

    @MainActor func testV332ZongxunBiographyReachesShunling() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("柴宗训")
        let result = app.buttons["search_person_fd_zongxun"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示柴宗训") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["为什么新郑有庆陵与顺陵"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("顺陵是973年柴宗训的归葬地", also: "庆陵是959年柴荣的葬所", in: app)
        shot("v332-shunling", app)
    }

    @MainActor func testV332YangtzeChapterReachesTheCoinAboveTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-huai-to-yangtze-957-958"]
        reach(chapter, in: app, attempts: 27)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v332_obj_coin"]
        revealAboveTabBar(reading, in: app)
        shot("v332-coin-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["永通泉货"].waitForExistence(timeout: 8))
        assertReadingText("把始铸列在959年七月", also: "记其为当十钱", in: app)
        shot("v332-coin", app)
    }

    @MainActor func testV331CopperEdictKeepsTheTwoOrdersSeparate() {
        let app = openSearchEvent("后周立监铸钱", id: "v331_copper_edict")
        XCTAssertTrue(app.staticTexts["显德二年九月1日（955）"].exists)
        openEventGuide("v331_obj_copper", title: "后周为何分两次调整寺院与铜器", in: app)
        assertReadingText("未经朝廷赐额的寺院停废", also: "955年五月", in: app)
        assertReadingText("官府法物、军器及某些寺观钟磬等可留", also: "铜镜", in: app)
        shot("v331-copper", app)
    }

    @MainActor func testV331QinFengReadingSeparatesTheTwoSurrenders() {
        let app = openSearchEvent("秦州赵玭献城", id: "v331_qin_defects")
        XCTAssertTrue(app.staticTexts["显德二年闰九月18日（955）"].exists)
        openEventGuide("v331_obj_qin", title: "秦、凤、成、阶怎样先后转入后周", in: app)
        assertReadingText("凤州仍有守军", also: "成、阶随即改隶", in: app)
        shot("v331-qin", app)
    }

    @MainActor func testV331HuaiRiverReadingDistinguishesTheTwoBridges() {
        let app = openSearchEvent("下蔡浮桥完工", id: "v331_xiacai_bridge")
        XCTAssertTrue(app.staticTexts["显德三年二月3日（956）"].exists)
        openEventGuide("v331_obj_shou", title: "后周为何先渡正阳，再把浮桥移到下蔡", in: app)
        assertReadingText("先退守正阳", also: "担心桥一失", in: app)
        shot("v331-bridges", app)
    }

    @MainActor func testV331KaifengSeparatesPlanningFromConstruction() {
        let app = openSearchEvent("柴荣下诏给大梁外城定界", id: "v331_city_plan")
        XCTAssertTrue(app.staticTexts["显德二年四月17日（955）"].exists)
        openEventGuide("v331_obj_capital", title: "柴荣怎样给大梁新城留出道路", in: app)
        assertReadingText("标出外城线", also: "趁农闲动工", in: app)
        shot("v331-kaifeng", app)
    }

    @MainActor func testV331SunShengBiographyDistinguishesEmbassyAndSurrender() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("孙晟")
        let result = app.buttons["search_person_v331_sun_sheng"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示孙晟") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["为什么在寿州城下拒绝替后周招降"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("刘仁赡在城上戎服行礼", also: "孙晟却劝他守城", in: app)
        shot("v331-sun", app)
    }

    @MainActor func testV331EnvoysReadingExplainsTheSixPrefecturesOffer() {
        let app = openSearchEvent("南唐提出割江北六州", id: "v331_six_prefectures")
        openEventGuide("v331_obj_envoys", title: "南唐求和时，名号、州县和岁输怎样一起谈", in: app)
        assertReadingText("南唐提出割江北六州并持续纳贡", also: "柴荣要江北诸郡", in: app)
        shot("v331-envoys", app)
    }

    @MainActor func testV331ReformOverviewReachesCataloguedCoinAboveTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-shizong-copper-capital-955-956"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v331_obj_coin"]
        revealAboveTabBar(reading, in: app)
        shot("v331-coin-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["周元通宝"].waitForExistence(timeout: 8))
        assertReadingText("国博将藏品定为后周周元通宝", also: "955年", in: app)
        shot("v331-coin", app)
    }

    @MainActor func testV330GaopingSeparatesTheBattleFromRetreat() {
        let app = openSearchEvent("柴荣在巴公原击败北汉军", id: "v54_m05")
        XCTAssertTrue(app.staticTexts["显德元年三月19日（954）"].exists)
        openEventGuide("v330_obj_gaoping", title: "高平取胜之后，后周为何撤离晋阳", in: app)
        assertReadingText("史彦超又在忻口附近战死", also: "焚弃部分军粮", in: app)
        shot("v330-gaoping", app)
    }

    @MainActor func testV330CampFarmlandLinksAssetsToCountyRegistration() {
        let app = openSearchEvent("后周撤营田务", id: "v330_camp_land")
        XCTAssertTrue(app.staticTexts["广顺三年正月14日（953）"].exists)
        openEventGuide("v330_obj_grain", title: "后周怎样重订牛皮、营田与盐禁", in: app)
        assertReadingText("随田负担税役", also: "原佃户以所佃田业登记州县", in: app)
        shot("v330-land", app)
    }

    @MainActor func testV330SonglingPreservesThePrimarySourcesDates() {
        let app = openSearchEvent("后周葬郭威于新郑嵩陵", id: "v330_songling_burial")
        XCTAssertTrue(app.staticTexts["显德元年四月（954）"].exists)
        openEventGuide("v330_obj_tomb", title: "后周太祖嵩陵", in: app)
        assertReadingText("以乙巳记为灵驾启程", also: "乙卯记为入葬", in: app)
        shot("v330-songling", app)
    }

    @MainActor func testV330LaterZhouPrintingLinksTheTwoEditions() {
        let app = openSearchEvent("田敏进呈", id: "v330_nine_classics")
        XCTAssertTrue(app.staticTexts["广顺三年六月9日（953）"].exists)
        openEventGuide("v330_obj_editions", title: "两套《九经》如何在五代末年刻印", in: app)
        assertReadingText("毋昭裔私人出资", also: "田敏在版刻完成后进呈印本", in: app)
        shot("v330-books", app)
    }

    @MainActor func testV330ChangshaRetreatLinksSupplyAndCivilianFlight() {
        let app = openSearchEvent("边镐夜离长沙", id: "v330_bian_retreat")
        openEventGuide("v330_obj_wuping", title: "南唐为何只守了一年长沙", in: app)
        assertReadingText("醴陵门桥发生坍塌", also: "援军未到时离城", in: app)
        shot("v330-changsha", app)
    }

    @MainActor func testV330ZhouXingfengBiographyLinksTheTwoReliefEpisodes() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("周行逢")
        let result = app.buttons["search_person_v330_zhou_xingfeng"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示周行逢") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["954年为什么在潭州而不是朗州开仓"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("三年前边镐曾开马氏仓", also: "同一城的救荒", in: app)
        shot("v330-zhou", app)
    }

    @MainActor func testV330WupingOverviewReachesLocalHistoryAboveTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-wuping-after-nantang-952-954"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v330_obj_wuping"]
        revealAboveTabBar(reading, in: app)
        shot("v330-wuping-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["南唐为何只守了一年长沙"].waitForExistence(timeout: 8))
    }

    @MainActor func testV329LaterHanSiegeTracksFoodAndLabor() {
        let app = openSearchEvent("河中存粮渐尽", id: "v329_hezhong_hunger")
        openEventGuide("v329_obj_siege", title: "围住河中以后，后汉怎样平三镇", in: app)
        assertReadingText("官军凭州县转运得粮", also: "民夫掘壕筑围", in: app)
        shot("v329-siege", app)
    }

    @MainActor func testV329HanCollapseKeepsCivilAndReignYearsVisible() {
        let app = openSearchEvent("后汉军败于刘子陂", id: "v54_reign_fd_chengyou_b")
        XCTAssertTrue(app.staticTexts["乾祐三年十一月21日（951）"].exists)
        openEventGuide("v329_obj_kaifeng", title: "从宫中清洗到澶州拥立", in: app)
        assertReadingText("官民房屋同遭抢掠", also: "持弓防卫", in: app)
        assertReadingText("军士用黄旗拥立", also: "次年正月在大梁即位", in: app)
        shot("v329-kaifeng", app)
    }

    @MainActor func testV329ZhouTaxReadingConnectsGrainAndMoney() {
        let app = openSearchEvent("后周即位诏禁仓库额外加收", id: "v329_zhou_granary")
        XCTAssertTrue(app.staticTexts["广顺元年正月5日（951）"].exists)
        openEventGuide("v329_obj_accounts", title: "从仓门到市井，后汉的钱粮如何收付", in: app)
        assertReadingText("官府收纳按八十，支出按七十七", also: "省陌", in: app)
        shot("v329-accounts", app)
    }

    @MainActor func testV329MaChuCapitalAndOutlyingPrefecturesHaveSeparatePaths() {
        let app = openSearchEvent("马希崇向边镐请降", id: "v54_reign_fd_chu_xichong_b")
        openEventGuide("v329_obj_hunan", title: "马楚亡后，潭州、朗州与桂州去了哪里", in: app)
        assertReadingText("朗州武平军仍在刘言等手中", also: "南汉又趁势取桂州", in: app)
        shot("v329-hunan", app)
    }

    @MainActor func testV329LiaoSourceDatesSeparatelyFromTheCoup() {
        let app = openSearchEvent("耶律璟即位，辽改元应历", id: "v55_reign_s_liao_muzong_a")
        XCTAssertTrue(app.staticTexts["应历元年九月8日（951）"].exists)
        openEventGuide("v329_obj_liao", title: "北汉请援与辽世宗、穆宗的交接", in: app)
        assertReadingText("九月癸亥", also: "火神淀", in: app)
        shot("v329-liao", app)
    }

    @MainActor func testV329BianHaoBiographyConnectsThePetitionAndRelief() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("边镐")
        let result = app.buttons["search_person_v329_bian_hao"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示边镐") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["开仓以后，边镐如何取得长沙人的一时支持"]
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("开马氏仓发粟", also: "瀏阳门楼", in: app)
        shot("v329-bian", app)
    }

    @MainActor func testV329MaChuOverviewLinksToTheMuseumCoin() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-ma-chu-end-948-951"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v329_obj_coin"]
        revealAboveTabBar(reading, in: app)
        shot("v329-coin-route", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["“天策府宝”鎏金铜钱"].waitForExistence(timeout: 8))
        assertReadingText("这件为铜质鎏金", also: "铜、铁两种", in: app)
        shot("v329-coin", app)
    }

    @MainActor func testV328ZhongduDistinguishesArmySurrenderFromCourtSubmission() {
        let app = openSearchEvent("率后晋北军降契丹", id: "v328_zhongdu_surrender")
        XCTAssertTrue(app.staticTexts["开运三年十二月10日（947）"].exists)
        openEventGuide("v328_obj_military", title: "阳城能脱围，中渡桥为何全军归降", in: app)
        assertReadingText("开运三年十二月丙寅", also: "石重贵奉表、辽主入汴各在其后", in: app)
        shot("v328-zhongdu", app)
    }

    @MainActor func testV328StoneInscriptionLinksPortInstitutionsToItsOwnDate() {
        let app = openSearchEvent("泉州开元寺立保大四年石经幢", id: "v328_quanzhou_stele")
        XCTAssertTrue(app.staticTexts["保大四年（946）"].exists)
        openEventGuide("v328_obj_stele", title: "王继勋造佛顶尊胜陀罗尼石经幢", in: app)
        assertReadingText("榷利院、海路都指挥", also: "施主姓名与官衔", in: app)
        assertReadingText("北宋元祐二年", also: "1087年", in: app)
        shot("v328-stele", app)
    }

    @MainActor func testV328StraitReadingDistinguishesJianzhouAndFuzhou() {
        let app = openSearchEvent("南唐攻克建州，王延政出降", id: "v54_reign_fd_min_yanzheng_b")
        XCTAssertTrue(app.staticTexts["开运二年八月24日（945）"].exists)
        openEventGuide("v328_obj_strait", title: "闽亡之后，建州、福州、泉州分别归谁", in: app)
        assertReadingText("福州已有一套不同的驻军和长官", also: "赐名弘义", in: app)
        shot("v328-strait", app)
    }

    @MainActor func testV328TaiyuanAccessionLinksToTheLaterHanNamingEdict() {
        let app = openSearchEvent("刘知远在晋阳即位", id: "v54_reign_fd_zhiyuan_a")
        XCTAssertTrue(app.staticTexts["天福十二年二月15日（947）"].exists)
        openEventGuide("v328_obj_taiyuan", title: "晋阳即位以后，后汉怎样接住汴州", in: app)
        assertReadingText("自称天福十二年", also: "停止为契丹括钱率帛", in: app)
        assertReadingText("才颁赦称汉", also: "复以汴州为东京", in: app)
        shot("v328-han", app)
    }

    @MainActor func testV328TaizongDeathPreservesTheConflictingDays() {
        let app = openSearchEvent("耶律德光北归途中去世", id: "v55_reign_s_liao_taizong_b")
        XCTAssertTrue(app.staticTexts["大同元年四月（947）"].exists)
        assertReadingText("杀胡林", also: "丁丑、栾城", in: app)
        openEventGuide("v63_obj_huailing", title: "怀陵的两位皇帝", in: app)
        assertReadingText("九月壬子朔葬怀陵", also: "同一陵区", in: app)
        shot("v328-huailing", app)
    }

    @MainActor func testV328LiRendaBiographyExplainsHisSeveralNames() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李仁达")
        let result = app.buttons["search_person_v328_li_renda"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示李仁达") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["弘义、达与孺赟是同一个人吗"]
        XCTAssertTrue(chapter.exists)
        chapter.tap()
        assertReadingText("李仁达被南唐赐名弘义", also: "孺赟", in: app)
        shot("v328-li", app)
    }

    @MainActor func testV328MacroReadingReachesThePortInscriptionAboveTheTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-fuzhou-quanzhou-after-min-945-947"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v328_obj_stele"]
        revealAboveTabBar(reading, in: app)
        shot("v328-dynasty", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["王继勋造佛顶尊胜陀罗尼石经幢"].waitForExistence(timeout: 8))
    }

    @MainActor func testV328LiaoSuccessionKeepsEnthronementAndEraChangeSeparate() {
        let app = openSearchEvent("耶律阮行柴册礼", id: "v328_tianlu")
        XCTAssertTrue(app.staticTexts["天禄元年九月16日（947）"].exists)
        openEventGuide("v328_obj_succession", title: "从恒州继立到怀陵安葬，辽廷怎样交接", in: app)
        assertReadingText("两军在横渡对峙", also: "改元天禄", in: app)
        shot("v328-succession", app)
    }

    @MainActor func testV327ZhenzhouAndXiangzhouRemainDistinct() {
        let app = openSearchEvent("镇州水门被打开", id: "v327_zhenzhou_taken")
        XCTAssertTrue(app.staticTexts["天福七年正月2日（942）"].exists)
        openEventGuide("v327_obj_two_an", title: "镇州与襄州，为什么有两场不同的围城", in: app)
        assertReadingText("成德节帅安重荣", also: "山南东道节帅安从进", in: app)
        assertReadingText("镇州失守在正月", also: "襄州失守在八月", in: app)
        shot("v327-two-an", app)
    }

    @MainActor func testV327ChanzhouKeepsBothHistoricalAccounts() {
        let app = openSearchEvent("晋与契丹战于澶州", id: "v327_chanzhou")
        XCTAssertTrue(app.staticTexts["天福九年三月1日（944）"].exists)
        openEventGuide("v327_obj_border", title: "从告丧国书到澶州河桥", in: app)
        assertReadingText("强调契丹突破晋军东面", also: "两书对战局的判断不同", in: app)
        shot("v327-chanzhou", app)
    }

    @MainActor func testV327GrainEventLinksToRuralLaborAndRiverWorks() {
        let app = openSearchEvent("分使诸道括民谷", id: "v327_grain_order")
        openEventGuide("v327_obj_finance", title: "盐商、谷仓与乡兵怎样承担军费", in: app)
        assertReadingText("恒州一度在免括名单内", also: "杜重威又请恢复征收", in: app)
        assertReadingText("滑州河决浸及五州", also: "调丁夫修塞", in: app)
        shot("v327-grain", app)
    }

    @MainActor func testV327CoinMoldKeepsMuseumAndDenominationEvidence() {
        let app = openSearchEvent("闽铸永隆通宝大铁钱", id: "v327_min_iron")
        openEventGuide("v327_obj_mold", title: "永隆通宝陶钱范", in: app)
        XCTAssertTrue(app.staticTexts["器物"].exists)
        assertReadingText("泉州海外交通史博物馆藏有", also: "厚1.6厘米", in: app)
        assertReadingText("大铁钱一当铅钱百", also: "大铁钱一当十", in: app)
        shot("v327-mold", app)
    }

    @MainActor func testV327MinChangesRetainIntercalaryCivilYear() {
        let app = openSearchEvent("福州朱文进和连重遇", id: "v327_fuzhou_wenjin_end")
        XCTAssertTrue(app.staticTexts["开运元年闰十二月29日（945）"].exists)
        assertReadingText("公元已进945年", also: "《新五代史》", in: app)
        shot("v327-min-end", app)
    }

    @MainActor func testV327SouthernHanKanglingShowsTwoEraNames() {
        let app = openSearchEvent("南汉刘龑葬广州康陵", id: "v327_han_kangling")
        XCTAssertTrue(app.staticTexts["南汉光天元年九月（942）"].exists)
        openEventGuide("v327_obj_lingnan", title: "番禺由刘龑到刘晟，继位经过几道手续", in: app)
        assertReadingText("大有十五年四月", also: "光天元年九月", in: app)
        shot("v327-han", app)
    }

    @MainActor func testV327DuChongweiBiographyCanJumpToTheFiscalEvidence() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杜重威")
        let result = app.buttons["search_person_v327_du_chongwei"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示杜重威") }
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["恒州获准免括，杜重威为什么再请取粮"]
        XCTAssertTrue(chapter.exists)
        chapter.tap()
        assertReadingText("恒、定因尤其饥困本获豁免", also: "请照其他州例", in: app)
        shot("v327-du", app)
    }

    @MainActor func testV327NanTangRegencyPrecedesTheNewEra() {
        let app = openSearchEvent("李昪病逝，李璟奉命监国", id: "v54_reign_fd_nt_bian_b")
        XCTAssertTrue(app.staticTexts["升元七年二月22日（943）"].exists)
        assertReadingText("正式即位、改元保大在三月", also: "南京江宁钦陵", in: app)
        openEventGuide("v327_obj_jinling", title: "李璟即位时，金陵朝廷有哪些争论", in: app)
        assertReadingText("先帝曾出府钱赎回被卖者", also: "已经发布的遗诏没有因此改变", in: app)
        shot("v327-nantang", app)
    }

    @MainActor func testV327MacroReadingShowsTheQuanzhouCoinMoldAboveTheTabBar() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-min-nantang-and-han-942-944"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v327_obj_mold"]
        revealAboveTabBar(reading, in: app)
        shot("v327-dynasty", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["永隆通宝陶钱范"].waitForExistence(timeout: 8))
    }

    @MainActor func testV326KaifengCapitalLeadsToTheWeiboSettlement() {
        let app = openSearchEvent("汴州为东京开封府", id: "v326_kaifeng_capital")
        XCTAssertTrue(app.staticTexts["天福三年十月（938）"].exists)
        openEventGuide("v326_obj_weibo", title: "广晋降后，后晋怎样分魏博", in: app)
        assertReadingText("相州设彰德军", also: "贝州设永清军", in: app)
        shot("v326-kaifeng-weibo", app)
    }

    @MainActor func testV326LandLaborAndCoinageStaySeparate() {
        let app = openSearchEvent("垦田满五顷", id: "v326_land_labor")
        openEventGuide("v326_obj_coin_land", title: "县里何时征役，铜钱由谁铸", in: app)
        assertReadingText("垦田达到五顷以上", also: "县里征徭的建议", in: app)
        assertReadingText("939年诏令指出私钱掺铅锡", also: "恢复官铸", in: app)
        shot("v326-land-coins", app)
    }

    @MainActor func testV326NanTangDistinguishesSurnameAndGivenName() {
        let app = openSearchEvent("金陵允复李姓", id: "v326_restore_li")
        XCTAssertTrue(app.staticTexts["天福四年正月23日（939）"].exists)
        openEventGuide("v326_obj_jinling", title: "李昪复姓以后，如何处置吴室与淮南边事", in: app)
        assertReadingText("939年正月允复李姓", also: "三月追尊唐吴王李恪", in: app)
        shot("v326-nantang", app)
    }

    @MainActor func testV326FuzhouPalaceFireKeepsItsIntercalaryDate() {
        let app = openSearchEvent("福州两都兵夜攻长春宫", id: "v54_reign_fd_min_jipeng_b")
        XCTAssertTrue(app.staticTexts["天福四年闰七月12日（939）"].exists)
        openEventGuide("v326_obj_fujian", title: "福州换主后，建州何以能分庭抗礼", in: app)
        assertReadingText("闰七月辛巳夜", also: "起火原因仍无确证", in: app)
        shot("v326-fuzhou", app)
    }

    @MainActor func testV326KanglingBurialShowsTheCivilYearAndKilnReading() {
        let app = openSearchEvent("马氏入葬吴越康陵", id: "v326_ma_burial")
        XCTAssertTrue(app.staticTexts["天福四年十二月25日（940）"].exists)
        openEventGuide("v326_obj_bowl", title: "吴越康陵出土越窑青瓷盂托", in: app)
        XCTAssertTrue(app.staticTexts["器物"].exists)
        assertReadingText("阅读图十五", also: "盂身和承托部分", in: app)
        assertReadingText("公元年，卒于939年", also: "落在940年", in: app)
        shot("v326-kangling-bowl", app)
    }

    @MainActor func testV326KanglingSearchOpensTheDocumentedTomb() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("吴越康陵")
        let tomb = app.buttons["search_tomb_v326_wy_kangling"]
        guard tomb.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示吴越康陵") }
        tomb.tap()
        XCTAssertTrue(app.staticTexts["浙江省杭州市临安区玲珑街道祥里村"].exists)
        assertReadingText("墓志自铭康陵", also: "恭穆夫人身份", in: app)
        shot("v326-kangling-tomb", app)
    }

    @MainActor func testV326XizhouCopperPillarConnectsTheSurrenderAndOath() {
        let app = openSearchEvent("马楚与溪州立铜柱", id: "v326_cast_column")
        openEventGuide("v326_obj_column", title: "溪州铜柱", in: app)
        assertReadingText("三州印", also: "彭士愁为溪州刺史", in: app)
        assertReadingText("原立地一带", also: "土司官制分别理解", in: app)
        shot("v326-xizhou", app)
    }

    @MainActor func testV326LiaoCourtRuleShowsCivilYearAndScope() {
        let app = openSearchEvent("辽诏契丹人授汉官", id: "v326_liao_court_rules")
        XCTAssertTrue(app.staticTexts["辽会同三年十二月25日（941）"].exists)
        openEventGuide("v326_obj_conference", title: "十六州移交后，谁有权安排边镇和部落", in: app)
        assertReadingText("契丹人授汉官者从汉仪", also: "领汉官的一类人", in: app)
        shot("v326-liao", app)
    }

    @MainActor func testV326DynastyContentsOpenTangHistoryReading() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-weibo-kaifeng-938-941"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v326_obj_tang_book"]
        revealAboveTabBar(reading, in: app)
        shot("v326-dynasty", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["后晋修唐史，怎样从诏命到成书"].waitForExistence(timeout: 8))
        assertReadingText("《旧五代史》记945年六月", also: "今天读到的书名", in: app)
    }

    @MainActor func testV326FanYanguangLongReadOpensFromSearch() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("范延光")
        let person = app.buttons["search_person_v326_fan_yanguang"]
        guard person.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示范延光") }
        person.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["从围城到素服出迎"]
        XCTAssertTrue(chapter.exists)
        chapter.tap()
        assertReadingText("朱宪和刘处让传话", also: "给铁券", in: app)
        shot("v326-fan", app)
    }

    @MainActor func testV325JinanReadingDistinguishesTheTwoSieges() {
        let app = openSearchEvent("晋安寨粮尽", id: "v325_jinan_camp")
        XCTAssertTrue(app.staticTexts["清泰三年闰十一月9日（936）"].exists)
        openEventGuide("v325_obj_taiyuan", title: "晋阳解围后，为什么晋安寨转入长围", in: app)
        assertReadingText("张敬达退入晋安寨", also: "草料和军粮用尽", in: app)
        assertReadingText("晋安寨仍在后唐军手中", also: "石敬瑭另日入洛", in: app)
        shot("v325-jinan", app)
    }

    @MainActor func testV325LaterTangEndKeepsTheIntercalaryCivilYear() {
        let app = openSearchEvent("李从珂在洛阳玄武楼自焚", id: "v54_reign_fd_congke_b")
        XCTAssertTrue(app.staticTexts["清泰三年闰十一月26日（937）"].exists)
        assertReadingText("公元937年", also: "石敬瑭随后另日进入洛城", in: app)
        shot("v325-luoyang", app)
    }

    @MainActor func testV325YanyunReadingRetainsBothAccountsOfYunzhou() {
        let app = openSearchEvent("后晋遣使交十六州图籍", id: "v55_e01")
        XCTAssertTrue(app.staticTexts["会同元年十一月（938）"].exists)
        openEventGuide("v325_obj_frontier", title: "十六州如何从约定进入州县交接", in: app)
        assertReadingText("亲至城下、吴峦降", also: "围攻半年不下", in: app)
        assertReadingText("才明确记后晋使者献十六州图籍", also: "先记在天福二年正月", in: app)
        shot("v325-yanyun", app)
    }

    @MainActor func testV325JinlingReadingDistinguishesRoyalPatentFromImperialAccession() {
        let app = openSearchEvent("徐诰在金陵即皇帝位", id: "v54_reign_fd_nt_bian_a")
        XCTAssertTrue(app.staticTexts["升元元年十月5日（937）"].exists)
        openEventGuide("v325_obj_jiangnan", title: "江都交出玺绶之前，金陵已有了什么", in: app)
        assertReadingText("二月吴遣宜阳王", also: "十月徐诰才即皇帝位", in: app)
        assertReadingText("故宫博物院资料采用", also: "直接书唐", in: app)
        shot("v325-jinling", app)
    }

    @MainActor func testV325MinReadingLinksPalaceGuardAndTaxes() {
        let app = openSearchEvent("闽国工程与征敛并起", id: "v325_min_taxes")
        openEventGuide("v325_obj_min", title: "福州换主以后，谁掌宫兵和财计", in: app)
        assertReadingText("次年王继鹏改元通文", also: "逃往吴越", in: app)
        assertReadingText("各项劳役并起", also: "果菜、畜禽征收", in: app)
        shot("v325-min", app)
    }

    @MainActor func testV325PaintedFigurinesPreserveTheirMuseumAndReignDate() {
        let app = openSearchEvent("徐诰在金陵即皇帝位", id: "v54_reign_fd_nt_bian_a")
        openEventGuide("v325_obj_figurines", title: "南唐李昪钦陵彩绘陶俑", in: app)
        assertReadingText("上海博物馆著录", also: "南京博物院调拨", in: app)
        assertReadingText("馆藏纪年为保大元年", also: "俑在今馆、陵墓在出土地", in: app)
        shot("v325-figurines", app)
    }

    @MainActor func testV325ZhaoDejunLongReadConnectsTheRoadToTheSiege() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("赵德钧")
        let result = app.buttons["search_person_fd_zhaodejun"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示赵德钧") }
        reach(result, in: app)
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["团柏谷与辽州为何不能看成同一座兵营"]
        XCTAssertTrue(chapter.exists)
        chapter.tap()
        assertReadingText("范延光所领魏博军另在辽州", also: "两支兵未能在晋安寨外共同攻击", in: app)
        shot("v325-zhao", app)
    }

    @MainActor func testV325DynastyContentsOpenTheTaiyuanReading() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-taiyuan-luoyang-936"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v325_obj_fieldwork"]
        revealAboveTabBar(reading, in: app)
        shot("v325-dynasty", app)
        reading.tap()
        assertReadingText("让镇州输绢", also: "另征镇、冀民车运粮", in: app)
    }

    @MainActor func testV325SongLiaoGuideConnectsToYanyunFromTheOtherDynasty() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 16)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-yanyun-handoff-936-938"]
        reach(chapter, in: app, attempts: 20)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v325_obj_frontier"]
        revealAboveTabBar(reading, in: app)
        shot("v325-liao-guide", app)
        reading.tap()
        assertReadingText("柳林册立一节", also: "按年输帛", in: app)
    }

    @MainActor func testV325QinlingSearchOpensTheSourcedTomb() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("南唐烈祖钦陵")
        let tomb = app.buttons["search_tomb_v325_qinling"]
        guard tomb.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示南唐烈祖钦陵") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["江苏省南京市江宁区祖堂山南麓"].exists)
        assertReadingText("钦陵与李璟顺陵并列", also: "保大元年", in: app)
        shot("v325-qinling", app)
    }

    @MainActor func testV324ShuReadingSeparatesLocalAppointmentsAndTheRoyalPatent() {
        let app = openSearchEvent("孟知祥用墨制", id: "v324_shu_black_edict")
        XCTAssertTrue(app.staticTexts["长兴四年二月2日（933）"].exists)
        openEventGuide("v324_obj_shu", title: "从两川罢兵到成都建蜀，任官权怎样移动", in: app)
        assertReadingText("以墨制任赵季良等五镇节度使", also: "八月册礼使才抵成都行礼", in: app)
        assertReadingText("闰正月在成都即帝位", also: "四月大赦改元明德", in: app)
        shot("v324-shu", app)
    }

    @MainActor func testV324AnChonghuiRecordsTheReportDateAndItsLimits() {
        let app = openSearchEvent("安重诲遇害的奏报", id: "v324_an_death_report")
        XCTAssertTrue(app.staticTexts["长兴二年闰五月12日（931）"].exists)
        openEventGuide("v324_obj_an", title: "安重诲离开枢密院之前，受命做了什么", in: app)
        assertReadingText("李从璋进入私第", also: "不能将所有人遇害都定在同一日", in: app)
        assertReadingText("遣苏愿与刘澄", also: "史书判断有诬词", in: app)
        shot("v324-an", app)
    }

    @MainActor func testV324ClassicsReadingDistinguishesStoneWoodAndPaper() {
        let app = openSearchEvent("后唐令国子监校定", id: "v54_c01")
        XCTAssertTrue(app.staticTexts["长兴三年二月19日（932）"].exists)
        openEventGuide("v54_obj_jiujing", title: "五代国子监校刻《九经》", in: app)
        assertReadingText("唐石经原有十二经", also: "后唐诏书所说九经另有经目", in: app)
        assertReadingText("953年田敏进", also: "石刻是校文的实物线索", in: app)
        shot("v324-classics", app)
    }

    @MainActor func testV324LuoyangFundingConnectsTheArmyToHouseholds() {
        let app = openSearchEvent("洛阳为筹军赏", id: "v324_rent")
        openEventGuide("v324_obj_court", title: "秦王宫门兵变与潞王从凤翔东进", in: app)
        assertReadingText("他误以为明宗已死", also: "明宗仍在世", in: app)
        assertReadingText("预借五个月的租直", also: "住在自家房屋的人", in: app)
        shot("v324-luoyang", app)
    }

    @MainActor func testV324MinReadingDistinguishesCoronationFromPortents() {
        let app = openSearchEvent("王延钧在福州称帝", id: "v324_min_emperor")
        openEventGuide("v324_obj_southern", title: "福州、长沙和钱塘，三种更立怎样并存", in: app)
        assertReadingText("用龙启年号", also: "当时有人以此言说服君主", in: app)
        assertReadingText("后唐先封吴王", also: "934年再封吴越王", in: app)
        shot("v324-south", app)
    }

    @MainActor func testV324TombGuideSeparatesBurialFromTheSuccession() {
        let app = openSearchEvent("钱镠葬于临安衣锦乡", id: "v324_qian_burial")
        openEventGuide("v324_obj_qian_tomb", title: "临安钱镠墓", in: app)
        assertReadingText("第六批保护名单", also: "吴汉月墓", in: app)
        assertReadingText("至934年正月才葬", also: "编年记三月庚戌", in: app)
        shot("v324-qianling", app)
    }

    @MainActor func testV324LiCongrongLongReadExplainsThePrinceAndTheMarshal() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李从荣")
        let result = app.buttons["search_person_fd_congrong"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示李从荣") }
        reach(result, in: app)
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["获任大元帅是否等同于确定继承"]
        XCTAssertTrue(chapter.exists)
        chapter.tap()
        assertReadingText("失去军权", also: "未颁出立皇太子的文书", in: app)
        shot("v324-li-congrong", app)
    }

    @MainActor func testV324DynastyContentsOpenTheClassicsReading() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-luoyang-933-934"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v54_obj_jiujing"]
        revealAboveTabBar(reading, in: app)
        shot("v324-guide", app)
        reading.tap()
        assertReadingText("中书省奏请依西京石经", also: "西京指长安", in: app)
    }

    @MainActor func testV323JingnanReadsTheGorgesAndTheRainAtJiangling() {
        let app = openSearchEvent("久雨断粮", id: "v323_jiangling_retreat")
        XCTAssertTrue(app.staticTexts["天成二年五月20日（927）"].exists)
        openEventGuide("v323_obj_gorges", title: "荆南为什么能守江陵，却难保峡江三州", in: app)
        assertReadingText("由自己任命刺史", also: "涪州是另行攻取而未得的目标", in: app)
        assertReadingText("围攻遇久雨", also: "吴军溯江难以及时抵达", in: app)
        shot("v323-gorges", app)
    }

    @MainActor func testV323JingnanSuccessionKeepsBothCalendarAccounts() {
        let app = openSearchEvent("高季兴在江陵去世", id: "v54_reign_fd_jn_jichang_b")
        XCTAssertTrue(app.staticTexts["天成三年十二月15日（929）"].exists)
        openEventGuide("v323_obj_gorges", title: "荆南为什么能守江陵，却难保峡江三州", in: app)
        assertReadingText("天成三年腊月高季兴去世", also: "南平世家系其事于长兴元年正月", in: app)
        shot("v323-jingnan-succession", app)
    }

    @MainActor func testV323DingzhouReadsWestGateSuppliesAndTheOpeningOfTheCity() {
        let app = openSearchEvent("马让能开门纳军", id: "v323_ding_fall")
        XCTAssertTrue(app.staticTexts["天成四年二月13日（929）"].exists)
        openEventGuide("v323_obj_ding", title: "定州围城，城外的粮从哪里来", in: app)
        assertReadingText("增修西关城", also: "三州所纳赋税", in: app)
        assertReadingText("未给出城内的粮账", also: "马让能从里面开门", in: app)
        shot("v323-dingzhou", app)
    }

    @MainActor func testV323SaltGuideDistinguishesTheTaxMarketsAndSaltOffices() {
        let app = openSearchEvent("云安等十三盐监改隶西川", id: "v323_salt_posts")
        openEventGuide("v323_obj_two", title: "争盐的两川为何合兵，又为何先分攻遂州、阆州", in: app)
        assertReadingText("汉州设三个税场", also: "云安等十三盐监", in: app)
        assertReadingText("山道狭窄", also: "转输中的民户逃入山谷", in: app)
        shot("v323-sichuan-salt", app)
    }

    @MainActor func testV323TaxReadingContinuesFromYeastToHouseholdGrainPrices() {
        let app = openSearchEvent("后唐许民制曲", id: "v323_yeast")
        openEventGuide("v323_obj_accounts", title: "馆券、酒曲和谷价怎样进入明宗朝奏议", in: app)
        assertReadingText("沿途使用官设馆驿的凭证", also: "由户部发给", in: app)
        assertReadingText("在秋税中按亩征五钱", also: "实际制曲者", in: app)
        assertReadingText("丰年谷价低", also: "卖新丝、新谷", in: app)
        shot("v323-accounts", app)
    }

    @MainActor func testV323HelingSearchIdentifiesTheChengduTomb() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("孟知祥和陵")
        let tomb = app.buttons["search_tomb_v323_meng_tomb"]
        guard tomb.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示孟知祥和陵") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["四川省成都市北郊磨盘山南麓"].exists)
        assertReadingText("长兴间在两川用兵", also: "934年", in: app)
        assertReadingText("成都的孟知祥墓", also: "河南的唐昭宗和陵", in: app)
        shot("v323-heling", app)
    }

    @MainActor func testV323DynastyContentsOpensTheTwoSichuans() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-two-sichuans-930"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v323_obj_mausoleum"]
        revealAboveTabBar(reading, in: app)
        shot("v323-dynasty-guide", app)
        reading.tap()
        assertReadingText("国务院公布的第六批", also: "唐昭宗的和陵在河南", in: app)
    }

    @MainActor func testV323SunGuangxianLongReadOpensFromSearch() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("孙光宪")
        let result = app.buttons["search_person_fd_sunguangxian"]
        guard result.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示孙光宪") }
        reach(result, in: app)
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["有了战船，为何劝高季兴暂缓攻楚"]
        XCTAssertTrue(chapter.exists)
        chapter.tap()
        assertReadingText("居民刚得喘息", also: "同楚开战", in: app)
        shot("v323-sun-guangxian", app)
    }

    @MainActor func testV323SouthernCourtsDistinguishTheChuPatentFromWuAccession() {
        let app = openSearchEvent("杨溥在江都即皇帝位", id: "v323_wu_emperor")
        XCTAssertTrue(app.staticTexts["天成二年十一月3日（927）"].exists)
        openEventGuide("v323_obj_south", title: "同在927年，长沙受册与江都称帝有何不同", in: app)
        assertReadingText("马殷依国王之制置官", also: "后唐仍保留", in: app)
        assertReadingText("养子徐知诰继续在江都", also: "徐知询握金陵兵权", in: app)
        shot("v323-southern-courts", app)
    }

    @MainActor func testV322FiscalReadingLinksSilkLoansAndMilitaryFood() {
        let app = openSearchEvent("汴州春霜损桑", id: "v322_silk_loan")
        openEventGuide("v322_obj_fiscal", title: "庄宗的朝廷为什么有钱也难发军粮", in: app)
        assertReadingText("州县上供归外府", also: "方镇贡献多入内府", in: app)
        assertReadingText("春霜伤桑", also: "租庸机关催令", in: app)
        assertReadingText("道路水潦和漕运迟滞", also: "罢租庸使及内勾司", in: app)
        shot("v322-fiscal", app)
    }

    @MainActor func testV322ShuSurrenderRetainsTheNextDayEntry() {
        let app = openSearchEvent("王衍在升迁桥出降", id: "v54_reign_fd_fs_wangyan_b")
        XCTAssertTrue(app.staticTexts["同光三年十一月27日（925）"].exists)
        openEventGuide("v322_obj_shu", title: "从散关到成都，前蜀的降表怎样送到唐军", in: app)
        assertReadingText("凤翔输送已难继续支持", also: "绵州一带的仓库、民房和浮梁遭毁", in: app)
        assertReadingText("十一月丙辰在升迁桥", also: "翌日大军才进入成都", in: app)
        shot("v322-shu-surrender", app)
    }

    @MainActor func testV322ChengduReadingDistinguishesTheEmpressOrderAndLaterEdict() {
        let app = openSearchEvent("郭崇韬在成都遇害", id: "v322_guo_death")
        XCTAssertTrue(app.staticTexts["同光四年正月7日（926）"].exists)
        openEventGuide("v322_obj_aftermath", title: "成都受降后，为什么唐军迟迟不能东返", in: app)
        assertReadingText("马彦珪带到成都的是皇后教", also: "李崧等又造敕以安军", in: app)
        assertReadingText("部下河中兵担心回朝也被杀", also: "孟知祥安抚西川吏民", in: app)
        shot("v322-chengdu", app)
    }

    @MainActor func testV322PalaceReadingSeparatesYeLuoyangAndAccession() {
        let app = openSearchEvent("兴教门兵变", id: "v54_reign_fd_cunxu_b")
        XCTAssertTrue(app.staticTexts["同光四年四月1日（926）"].exists)
        openEventGuide("v322_obj_palace", title: "邺都军变、洛阳兵变和李嗣源即位是怎样相接的", in: app)
        assertReadingText("返经贝州又奉命停留", also: "二月入邺都", in: app)
        assertReadingText("四月朔郭从谦率从马直攻兴教门", also: "庄宗中箭去世", in: app)
        assertReadingText("四月丙午李嗣源在庄宗柩前即位", also: "其后改元天成", in: app)
        shot("v322-palace", app)
    }

    @MainActor func testV322MinEpitaphMatchesTheAnnalsWithoutShiftingCivilYear() {
        let app = openSearchEvent("闽王王审知去世", id: "v54_reign_fd_min_shenzhi_b")
        XCTAssertTrue(app.staticTexts["同光三年十二月12日（925）"].exists)
        openEventGuide("v322_obj_epitaph", title: "王审知墓志与任内明墓志", in: app)
        assertReadingText("出土王审知墓志和夫人任内明墓志", also: "墓葬地点和展示地点", in: app)
        assertReadingText("和编年写的辛未相合", also: "仍属公元925年", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let chronicle = app.buttons["source_v322_min_grave"]
        revealAboveTabBar(chronicle, in: app)
        XCTAssertTrue(chronicle.label.contains("福州市地方志"))
        shot("v322-min-epitaph", app)
    }

    @MainActor func testV322MinTombSeparatesTheGraveAndExhibitionLocations() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("闽王王审知墓")
        let tomb = app.buttons["search_tomb_v322_min_tomb"]
        guard tomb.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示闽王王审知墓") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["福建省福州市晋安区新店镇斗顶山一带"].exists)
        assertReadingText("王审知初葬之地与迁葬之地不同", also: "现墓址采用地方志", in: app)
        assertReadingText("闽王祠陈列的墓志", also: "斗顶山墓址在不同地点", in: app)
        shot("v322-min-tomb", app)
    }

    @MainActor func testV322MinSuccessionCarriesLunarDecemberIntoTheCivilYear() {
        let app = openSearchEvent("王延禀先入福州", id: "v54_reign_fd_min_yanhan_b")
        XCTAssertTrue(app.staticTexts["天成元年十二月8日（927）"].exists)
        openEventGuide("v322_obj_min", title: "王审知去世后，福州与建州的兵怎样重新站队", in: app)
        assertReadingText("说延钧同日到", also: "翌日到", in: app)
        assertReadingText("属于当时的指控", also: "墓志只能核卒日", in: app)
        shot("v322-min-succession", app)
    }

    @MainActor func testV322DongdanReadingKeepsWarAndAdministrationDistinct() {
        let app = openSearchEvent("忽汗改称天福", id: "v96s_liao_bohai")
        XCTAssertTrue(app.staticTexts["天显元年二月（926）"].exists)
        openEventGuide("v322_obj_dongdan", title: "渤海王出降后，东丹为何还需要再置官", in: app)
        assertReadingText("之后城内仍有抵抗", also: "围忽汗", in: app)
        assertReadingText("二月丙午记改渤海为东丹", also: "契丹宗室、大臣和渤海旧臣", in: app)
        shot("v322-dongdan", app)
    }

    @MainActor func testV322KhitanSuccessionRetainsTheChronicleAndDongdanRoute() {
        let app = openSearchEvent("阿保机在扶余府去世", id: "v55_reign_s_liao_taizu_b")
        XCTAssertTrue(app.staticTexts["天显元年七月（926）"].exists)
        assertReadingText("次日壬午皇后称制", also: "人皇王的耶律倍", in: app)
        openEventGuide("v322_obj_dongdan", title: "渤海王出降后，东丹为何还需要再置官", in: app)
        assertReadingText("耶律倍留治东丹", also: "继位人选", in: app)
        shot("v322-liao-succession", app)
    }

    @MainActor func testV322DynastyContentsOpenTheChengduHandover() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-court-and-shu-925"]
        reach(chapter, in: app, attempts: 25)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v322_obj_aftermath"]
        revealAboveTabBar(reading, in: app)
        shot("v322-dynasty-guide", app)
        reading.tap()
        assertReadingText("让任圜暂管事务以待新帅", also: "后唐另任孟知祥", in: app)
    }

    @MainActor func testV321ChengdeReadingShowsTwoAppointmentsAndTheSiege() {
        let app = openSearchEvent("镇州夜纳晋军", id: "v321_chengde_entry")
        XCTAssertTrue(app.staticTexts["天祐十九年九月29日（922）"].exists)
        assertReadingText("李再丰内应", also: "李再丰之子李冲", in: app)
        openEventGuide("v321_obj_chengde", title: "王镕遇害后，镇州为什么还能守一年多", in: app)
        assertReadingText("四月暂授张文礼成德留后", also: "八月获晋王任为留后", in: app)
        assertReadingText("城中人员又曾出围夺粮", also: "天明兵毕入", in: app)
        shot("v321-siege", app)
    }

    @MainActor func testV321WangEpitaphKeepsTheDifferentYearsDistinct() {
        let app = openSearchEvent("曲阳墓志记王处直", id: "v321_epitaph_death")
        XCTAssertTrue(app.staticTexts["天祐二十年正月18日（923）"].exists)
        openEventGuide("v321_obj_epitaph", title: "王处直墓志与四神志盖", in: app)
        assertReadingText("志盖四周刻四神", also: "散乐图浮雕则在后室", in: app)
        assertReadingText("即公元923年", also: "922年正月前后", in: app)
        assertReadingText("志文提供了可核的称谓", also: "传世史籍却记王都囚父夺军府", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let county = app.buttons["source_v321_county"]
        revealAboveTabBar(county, in: app)
        XCTAssertTrue(county.label.contains("曲阳县志"))
        shot("v321-epitaph", app)
    }

    @MainActor func testV321TangEstablishmentPrecedesTheCaptureOfDaliang() {
        let app = openSearchEvent("李存勖在魏州牙城南即位", id: "v54_reign_fd_cunxu_a")
        XCTAssertTrue(app.staticTexts["同光元年四月25日（923）"].exists)
        openEventGuide("v321_obj_founding", title: "李存勖称帝以前，魏州行台已经做了什么", in: app)
        assertReadingText("反对梁尚存时让晋王直接称帝", also: "张承业", in: app)
        assertReadingText("四月己巳", also: "建号大唐并改元同光", in: app)
        shot("v321-founding", app)
    }

    @MainActor func testV321DaliangReadingDistinguishesTheCityAndArmySurrenders() {
        let app = openSearchEvent("后唐军入大梁", id: "v54_p02")
        XCTAssertTrue(app.staticTexts["同光元年十月9日（923）"].exists)
        assertReadingText("段凝等另率在外人马", also: "壬午请降", in: app)
        openEventGuide("v321_obj_beyond_river", title: "从郓州到大梁，后唐为何仍要守黄河渡口", in: app)
        assertReadingText("城中已经断粮三日", also: "居民出逃", in: app)
        assertReadingText("朱友贞先死，次日后唐军入大梁", also: "后来才到封丘请降", in: app)
        shot("v321-daliang", app)
    }

    @MainActor func testV321LuoyangArrivalKeepsTheOriginalLunarMonth() {
        let app = openSearchEvent("后唐车驾抵洛阳", id: "v321_luoyang")
        XCTAssertTrue(app.staticTexts["同光元年十二月1日（924）"].exists)
        assertReadingText("已经进入公元924年", also: "四月在魏州即位", in: app)
        openEventGuide("v321_obj_courts", title: "同光初年各地怎样接收新的诏令", in: app)
        assertReadingText("唐使最初称奉诏", also: "皇帝致书吴国主", in: app)
        shot("v321-luoyang", app)
    }

    @MainActor func testV321QuyangTombShowsTheExcavationAndPerson() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("王处直墓")
        let tomb = app.buttons["search_tomb_v321_wang_tomb"]
        guard tomb.waitForExistence(timeout: 8) else { return XCTFail("搜索未显示曲阳王处直墓") }
        reach(tomb, in: app)
        tomb.tap()
        assertReadingText("墓葬青石砌筑", also: "后室散乐图", in: app)
        shot("v321-quyang", app)
    }

    @MainActor func testV321DynastyContentsOpenTheHebeiRegimeChanges() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-chengde-dingzhou-922"]
        reach(chapter, in: app, attempts: 24)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v321_obj_dingzhou"]
        revealAboveTabBar(reading, in: app)
        shot("v321-dynasty-guide", app)
        reading.tap()
        assertReadingText("王郁要求成为继承人", also: "王都得知后囚王处直", in: app)
        shot("v321-dingzhou", app)
    }

    @MainActor func testV320WolfRiverSeparatesTheTwoBattlesAndSources() {
        let app = openSearchEvent("狼山江之战", id: "v320_wolf")
        XCTAssertTrue(app.staticTexts["贞明五年四月8日（919）"].exists)
        assertReadingText("彭力战后自杀", also: "彭被吴越所斩", in: app)
        openEventGuide("v320_obj_river_war", title: "狼山江胜了，吴越为何又在无锡失利", in: app)
        assertReadingText("六月吴在沙山还击", also: "于无锡遭徐温击退", in: app)
        assertReadingText("送归无锡所俘人员", also: "钱镠也派使议和", in: app)
        shot("v320-wolf-river", app)
    }

    @MainActor func testV320WuSuccessionDistinguishesRegencyKingshipAndEmperorship() {
        let app = openSearchEvent("杨溥即吴国王位", id: "v54_reign_fd_wu_pu_a")
        XCTAssertTrue(app.staticTexts["武义二年六月18日（920）"].exists)
        openEventGuide("v320_obj_wu_state", title: "杨隆演怎样建吴国，杨溥又怎样入继", in: app)
        assertReadingText("未见这起诉讼的最终裁决", also: "杨廷式认为应追查上级", in: app)
        assertReadingText("丹杨郡公杨溥先监国", also: "927年杨溥才即皇帝位", in: app)
        shot("v320-wu-succession", app)
    }

    @MainActor func testV320DeshengReadingDistinguishesTheTwoBridges() {
        let app = openSearchEvent("王瓒经营杨村", id: "v320_yangcun")
        openEventGuide("v320_obj_rivers", title: "德胜和杨村为何要在黄河两岸筑城", in: app)
        assertReadingText("调洛阳竹木为浮梁", also: "用苇索维系大船", in: app)
        assertReadingText("梁在潘张筑垒储粮", also: "回军遇伏", in: app)
        shot("v320-desheng", app)
    }

    @MainActor func testV320TongzhouReadingShowsGrainPricesAndSeparateCommissions() {
        let app = openSearchEvent("多军会集河中", id: "v320_price")
        openEventGuide("v320_obj_tongzhou", title: "同州一地如何使梁、晋重新调兵", in: app)
        assertReadingText("后梁不允", also: "从晋王取得给朱令德的任命", in: app)
        assertReadingText("草料与粮价高涨", also: "没有连续的市价账", in: app)
        shot("v320-tongzhou", app)
    }

    @MainActor func testV320KhitanScriptHasDifferentDatesForCreationAndIssue() {
        let app = openSearchEvent("契丹大字完成并颁行", id: "v320_script_issue")
        XCTAssertTrue(app.staticTexts["神册五年九月14日（920）"].exists)
        openEventGuide("v320_obj_script", title: "契丹大字何时创制，又何时颁行", in: app)
        assertReadingText("前一条是开始创制", also: "成书后推行", in: app)
        assertReadingText("壬寅是该月第十四日", also: "闰六月记官职任命", in: app)
        shot("v320-khitan-script", app)
    }

    @MainActor func testV320StarMapUsesMuseumCatalogueAndExcavationContext() {
        let app = openSearchEvent("狼山江之战", id: "v320_wolf")
        openEventGuide("v320_obj_star", title: "钱元瓘墓石刻星图", in: app)
        assertReadingText("1965年石刻出土", also: "后晋天福六年（941）", in: app)
        assertReadingText("现存石刻星数183颗", also: "原刻数是不同的统计口径", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let catalogue = app.buttons["source_v320_star"]
        revealAboveTabBar(catalogue, in: app)
        XCTAssertTrue(catalogue.label.contains("杭州孔庙碑林"))
        XCTAssertTrue(app.staticTexts["sourceKind_v320_star"].label.contains("文博机构"))
        shot("v320-star-map", app)
    }

    @MainActor func testV320DynastyContentsLeadToShuTour() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-wu-shu-920"]
        reach(chapter, in: app, attempts: 23)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v320_obj_shu_tour"]
        revealAboveTabBar(reading, in: app)
        shot("v320-dynasty-guide", app)
        reading.tap()
        assertReadingText("画船沿江排列", also: "州县须供办", in: app)
        shot("v320-shu-tour", app)
    }

    @MainActor func testV319YouzhouLinksTwoAccountsOfTheMutinyAndRelief() {
        let app = openSearchEvent("祁沟关新募军哗变", id: "v319_qigou")
        XCTAssertTrue(app.staticTexts["天祐十四年二月15—16日（917）"].exists)
        assertReadingText("翌晨杀存矩", also: "为众所拥", in: app)
        openEventGuide("v319_obj_youzhou", title: "幽州如何从征马之乱走到两路来援", in: app)
        assertReadingText("卖十牛换一战马", also: "变卖家产", in: app)
        assertReadingText("庚子过大房岭", also: "暑雨时太祖先班师", in: app)
        shot("v319-youzhou", app)
    }

    @MainActor func testV319HuliuCarriesLunarDecemberIntoTheCivilYear() {
        let app = openSearchEvent("胡柳陂之战", id: "v319_huliu")
        XCTAssertTrue(app.staticTexts["天祐十五年十二月24日（919）"].exists)
        shot("v319-huliu-date", app)
        openEventGuide("v319_obj_yellow", title: "黄河冰、水与营垒为何不断改变梁晋攻守", in: app)
        assertReadingText("晋军辎重队列被冲散", also: "傍晚转而击退梁军", in: app)
        assertReadingText("魏博白丁、守城临时所需的市人", also: "双方伤亡都重", in: app)
        shot("v319-yellow-river", app)
    }

    @MainActor func testV319WuTaxReadingKeepsTheThreeChangesDistinct() {
        let app = openSearchEvent("吴减旧欠与丁口钱", id: "v319_new_tax")
        openEventGuide("v319_obj_wutax", title: "广陵政变之后，徐知诰怎样改变吴的赋税", in: app)
        assertReadingText("主张免丁口钱", also: "谷、帛缴纳", in: app)
        assertReadingText("并奉吴王命免除部分旧欠", also: "变卖自己的产品", in: app)
        shot("v319-wu-tax", app)
    }

    @MainActor func testV319QianzhouReadingConnectsRiverPilotsAndSeaTribute() {
        let app = openSearchEvent("虔州失守后，吴越入梁贡使", id: "v319_route_sea")
        openEventGuide("v319_obj_qianzhou", title: "虔州为什么先议解围，随后又被吴占领", in: app)
        assertReadingText("熟悉赣石水道的水工", also: "军队很快行抵城外", in: app)
        assertReadingText("改从海道往登、莱", also: "十一月虔州失守", in: app)
        shot("v319-qianzhou", app)
    }

    @MainActor func testV319YonglingJadeTextCorroboratesBurialDate() {
        let app = openSearchEvent("前蜀葬王建于永陵", id: "v319_bury_wang")
        XCTAssertTrue(app.staticTexts["光天元年十一月3日（918）"].exists)
        openEventGuide("v319_obj_yongling_jade", title: "成都永陵出土王建玉哀册", in: app)
        assertReadingText("光天元年六月壬寅朔", also: "壬申为初三", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let education = app.buttons["source_v319_jade"]
        revealAboveTabBar(education, in: app)
        XCTAssertTrue(education.label.contains("香港教育局"))
        shot("v319-yongling-jade", app)
    }

    @MainActor func testV319SouthernHanStoneDistinguishesTheTwoGuangtianEras() {
        let app = openSearchEvent("刘岩在番禺称帝", id: "v319_great_yue")
        XCTAssertTrue(app.staticTexts["乾亨元年八月16日（917）"].exists)
        openEventGuide("v319_obj_kangling_stone", title: "南汉康陵高祖哀册文碑", in: app)
        assertReadingText("卒于南汉大有十五年", also: "都是公元942年", in: app)
        assertReadingText("前蜀王建玉哀册", also: "却是918年", in: app)
        shot("v319-kangling-stele", app)
    }

    @MainActor func testV319DelingSearchShowsLiuYinAndTheArchaeologicalSite() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("刘隐德陵")
        let tomb = app.buttons["search_tomb_v319_han_deling"]
        guard tomb.waitForExistence(timeout: 8) else { return XCTFail("南汉德陵未显示在搜索结果中") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["陵寝与历史"].waitForExistence(timeout: 5))
        assertReadingText("竖穴土坑砖室结构", also: "由其弟建国后追号", in: app)
        shot("v319-deling", app)
    }

    @MainActor func testV318WeiboMutinyLinksFamilyTransfersToTheNewGarrison() {
        let app = openSearchEvent("魏州军户怨迁", id: "v318_mutiny")
        XCTAssertTrue(app.staticTexts["乾化五年三月29日（915）"].exists)
        openEventGuide("v318_obj_weibo", title: "魏博分镇为何使军户不肯迁走", in: app)
        assertReadingText("迁走的军户却有老幼和亲邻", also: "分财分兵", in: app)
        assertReadingText("六月朔贺德伦才把印节交给李存勖", also: "相州等地仍需另取", in: app)
        let profile = app.buttons["explore_fd_hedelun"]
        revealAboveTabBar(profile, in: app)
        shot("v318-weibo-reading", app)
        profile.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "贺德伦")
    }

    @MainActor func testV318GrainRequestDoesNotBecomeAnAllocation() {
        let app = openSearchEvent("莘县梁军缺粮", id: "v318_shen_grain")
        openEventGuide("v318_obj_grain", title: "晋梁在河上作战，粮从哪里来", in: app)
        assertReadingText("十斛。这是将领奏对", also: "史书未说足数发放", in: app)
        assertReadingText("府库已耗", also: "六州困于催税", in: app)
        shot("v318-army-grain", app)
    }

    @MainActor func testV318BeizhouDistinguishesPetitionAndLabor() {
        let app = openSearchEvent("贝州居民请求围城护耕", id: "v318_ditch")
        openEventGuide("v318_obj_beizhou", title: "贝州从护耕请求走到长期围城", in: app)
        assertReadingText("州民请求堑城以安农耕", also: "八县实际分担的工役", in: app)
        assertReadingText("编年记城中缺粮", also: "没有同期名簿可验证", in: app)
        shot("v318-beizhou-siege", app)
    }

    @MainActor func testV318ShenceDistinguishesThePetitionAndTheAccessionCeremony() {
        let app = openSearchEvent("耶律阿保机在龙化州", id: "v318_shence")
        XCTAssertTrue(app.staticTexts["神册元年二月11日（916）"].exists)
        shot("v318-shence-date", app)
        openEventGuide("v318_obj_shence", title: "契丹开国为何会有907与916两种写法", in: app)
        assertReadingText("二月丙戌朔记群臣请上尊号", also: "初一与十一", in: app)
        let related = app.buttons["explore_s_liao_han_yanhui"]
        revealAboveTabBar(related, in: app)
        shot("v318-shence-sources", app)
        related.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "韩延徽")
    }

    @MainActor func testV318SteleRemainsLeadToTheExcavationCatalogue() {
        let app = openSearchEvent("契丹军俘晋振武节度使", id: "v318_capture_two")
        assertReadingText("攻蔚州", also: "破朔州", in: app)
        openEventGuide("v318_obj_turtle", title: "辽祖陵龟趺山碑楼基址与太祖纪功碑残片", in: app)
        assertReadingText("由于石块破碎", also: "完整日次不能直接读出", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let report = app.buttons["source_v318_report"]
        revealAboveTabBar(report, in: app)
        XCTAssertTrue(report.label.contains("辽祖陵"))
        shot("v318-stele-excavation", app)
    }

    @MainActor func testV318DynastyContentsLinkToTheWeiboGarrisonReading() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-weibo-915"]
        reach(chapter, in: app, attempts: 20)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v318_obj_grain"]
        revealAboveTabBar(reading, in: app)
        shot("v318-weibo-guide", app)
        reading.tap()
        assertReadingText("府库已耗", also: "六州困于催税", in: app)
    }

    @MainActor func testV318NewShuEraRetainsPreviousLunarYear() {
        let app = openSearchEvent("前蜀颁诏次年改元天汉", id: "v318_han_dynasty")
        XCTAssertTrue(app.staticTexts["通正元年十二月27日（917）"].exists)
        assertReadingText("以通正元年旧历系此诏", also: "已入公元917年", in: app)
        shot("v318-shu-rollover", app)
    }

    @MainActor func testV318MinReliefLinksTheHistoricalRegionalActors() {
        let app = openSearchEvent("闽兵屯雩都", id: "v318_min_aid")
        XCTAssertTrue(app.staticTexts["贞明四年七月（918）"].exists)
        assertReadingText("闽军屯雩都", also: "吴越兵另攻信州", in: app)
        openEventGuide("v318_obj_routes", title: "东南贡使如何经福建与湖南赴梁", in: app)
        assertReadingText("在汀州宁化置铅场", also: "主要流通范围", in: app)
        shot("v318-southeast-routes", app)
    }

    @MainActor func testV318SongLiaoContentsReachTheSharedFoundingReading() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_song_liao_xia_jin"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_song_liao_xia_jin"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_slxj-khitan-founding"]
        reach(chapter, in: app, attempts: 15)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v318_obj_shence"]
        revealAboveTabBar(reading, in: app)
        shot("v318-liao-guide", app)
        reading.tap()
        assertReadingText("二月丙戌朔记群臣请上尊号", also: "初一与十一", in: app)
    }

    @MainActor func testV317LiangAccessionDistinguishesConcealedDeathFromEnthronement() {
        let app = openSearchEvent("朱友珪发丧", id: "v317_gui_reign")
        XCTAssertTrue(app.staticTexts["乾化二年六月5日（912）"].exists)
        assertReadingText("《新五代史》家人传写六月既望", also: "采用编年的即位日", in: app)
        shot("v317-gui-accession", app)
        openEventGuide("v317_obj_palace", title: "后梁两次宫变怎样牵动东西两都", in: app)
        assertReadingText("次日宫中传出假诏", also: "公开发丧并即位", in: app)
        let person = app.buttons["explore_fd_zhuyouwen"]
        revealAboveTabBar(person, in: app)
        person.tap()
        XCTAssertEqual(app.staticTexts["personName"].label, "朱友文")
        shot("v317-youwen-profile", app)
    }

    @MainActor func testV317CaptureCarriesTheCivilYearAcrossLunarDecember() {
        let app = openSearchEvent("刘守光在燕乐被捕", id: "v317_yanguards")
        XCTAssertTrue(app.staticTexts["天祐十年十二月6日（914）"].exists)
        shot("v317-yanguards-date", app)
        openEventGuide("v317_obj_youzhou", title: "幽州为何守到两年后的冬天", in: app)
        assertReadingText("梁末帝纪写在十二月", also: "已跨入公元914年", in: app)
        shot("v317-youzhou-chronology", app)
    }

    @MainActor func testV317TombSearchRetainsRecordedCountyAndUncertainLocation() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("朱温宣陵")
        let tomb = app.buttons["search_tomb_v317_xuanling_tomb"]
        guard tomb.waitForExistence(timeout: 8) else { return XCTFail("后梁宣陵未显示在搜索结果中") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["陵寝与历史"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["史书记作河南府伊阙县。墓室的现代确切位置另待实物证据。"].exists)
        assertReadingText("本纪注文补古县名", also: "祔入宣陵", in: app)
        shot("v317-xuanling", app)
    }

    @MainActor func testV317WangYuanyingLinksPalaceConflictAndPrinceProfile() {
        let app = openSearchEvent("王元膺在龙跃池附近被杀", id: "v317_yuan_end")
        openEventGuide("v317_obj_heir", title: "前蜀东宫为何从开府掌军走到宫城兵争", in: app)
        assertReadingText("作元坦", also: "作宗坦", in: app)
        assertReadingText("史书中的谋反指控", also: "当事人言辞", in: app)
        let prince = app.buttons["explore_fd_wangyuanying"]
        revealAboveTabBar(prince, in: app)
        shot("v317-shu-heir", app)
        prince.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "王元膺")
    }

    @MainActor func testV317GuangchengEditionSeparatesTheTwoVolumeCounts() {
        let app = openSearchEvent("杜光庭进号广成先生", id: "v317_seal_du")
        openEventGuide("v317_obj_guangcheng", title: "涵芬楼影印道藏本《广成集》", in: app)
        assertReadingText("BA89395795", also: "影印正统道藏本", in: app)
        assertReadingText("《广成集》一百卷", also: "现存影印本是十七卷", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let catalogue = app.buttons["source_v317_catalog"]
        revealAboveTabBar(catalogue, in: app)
        XCTAssertTrue(catalogue.label.contains("CiNii Books"))
        shot("v317-guangcheng-sources", app)
    }

    @MainActor func testV317DynastyGuideLinksGarrisonAndCivilians() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-liang-court-hebei"]
        reach(chapter, in: app, attempts: 18)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v317_obj_hebei"]
        revealAboveTabBar(reading, in: app)
        shot("v317-dynasty-guide", app)
        reading.tap()
        assertReadingText("归化军名字相近", also: "顺化", in: app)
    }

    @MainActor func testV316LuzhouConnectsSiegeAndRecovery() {
        let app = openSearchEvent("晋军破上党夹寨", id: "v316_luzhou")
        XCTAssertTrue(app.staticTexts["天祐五年五月1日（908）"].exists)
        openEventGuide("v316_obj_shangdang", title: "上党围城怎样影响河东继承和潞州生计", in: app)
        assertReadingText("切断内外供给", also: "丁会归河东", in: app)
        assertReadingText("李嗣昭劝课农桑、宽租缓刑", also: "才经数年恢复", in: app)
        let profile = app.buttons["explore_fd_lisizhao"]
        revealAboveTabBar(profile, in: app)
        shot("v316-luzhou-recovery", app)
        profile.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "李嗣昭")
        shot("v316-lisizhao", app)
    }

    @MainActor func testV316GuanglingDistinguishesActingAndFormalAppointments() {
        let app = openSearchEvent("广陵奉史氏教", id: "v316_yang_regency")
        XCTAssertTrue(app.staticTexts["天祐五年五月9日（908）"].exists)
        openEventGuide("v316_obj_guangling", title: "从杨渥遇害到杨隆演受封，广陵经历了什么", in: app)
        assertReadingText("经李俨承制领节", also: "910年另见嗣吴王", in: app)
        let profile = app.buttons["explore_fd_yankeqiu"]
        revealAboveTabBar(profile, in: app)
        shot("v316-guangling", app)
        profile.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "严可求")
    }

    @MainActor func testV316EarlierYangWoCardShowsHowHeLostPower() {
        let app = openSearchEvent("杨渥失权与广陵换帅", id: "v54_reign_fd_wu_wo_b")
        assertReadingText("907年两牙杀其亲信", also: "908年张颢遣纪祥等杀杨渥", in: app)
        openEventGuide("v316_obj_guangling", title: "从杨渥遇害到杨隆演受封，广陵经历了什么", in: app)
        assertReadingText("经李俨承制领节", also: "910年另见嗣吴王", in: app)
        shot("v316-yang-wo-sequence", app)
    }

    @MainActor func testV316TeaOfficesDistinguishTransportFromTributeQuantity() {
        let app = openSearchEvent("马殷奏置回图务", id: "v316_tea_offices")
        openEventGuide("v316_obj_tea", title: "湖南的茶怎样成为商货、贡物与军费", in: app)
        assertReadingText("民间采茶、跨镇商贩", also: "未列各处茶户", in: app)
        assertReadingText("二十五万斤是岁贡所列数字", also: "没有逐年交割账册", in: app)
        shot("v316-chu-tea", app)
    }

    @MainActor func testV316BaixiangConnectsRolloverAndCivilianDisplacement() {
        let app = openSearchEvent("王景仁率梁军进屯柏乡", id: "v316_camp")
        XCTAssertTrue(app.staticTexts["开平四年十二月21日（911）"].exists)
        shot("v316-baixiang-rollover", app)
        openEventGuide("v316_obj_baix", title: "深冀借戍怎样演变成柏乡合战", in: app)
        assertReadingText("魏州仍在梁手", also: "掳走壮丁、杀害老弱", in: app)
        shot("v316-baixiang-aftermath", app)
    }

    @MainActor func testV316YonglingReliefConnectsPhysicalEvidenceAndMuseumSource() {
        let app = openSearchEvent("王建在成都祀南郊", id: "v316_shu_altar")
        openEventGuide("v316_obj_music", title: "前蜀王建永陵二十四伎乐石刻", in: app)
        assertReadingText("伎乐浮雕列于棺床腰部", also: "南面居中一对是舞伎", in: app)
        assertReadingText("具体908年郊祭用过哪些曲子", also: "须另查", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v316_music"]
        revealAboveTabBar(museum, in: app)
        XCTAssertTrue(museum.label.contains("成都博物馆"))
        shot("v316-yongling-source", app)
    }

    @MainActor func testV316CalendarAndEraRemainDistinct() {
        let app = openSearchEvent("所进《永昌历》", id: "v316_calendar")
        XCTAssertTrue(app.staticTexts["武成二年十月2日（909）"].exists)
        openEventGuide("v316_obj_ritual", title: "前蜀建国后，怎样定礼仪、历法与储位", in: app)
        assertReadingText("909年十月初二", also: "武成和后来永平", in: app)
        shot("v316-shu-calendar", app)
    }

    @MainActor func testV316YonglingSearchFindsWangJiansTombInChengdu() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("王建永陵")
        let tomb = app.buttons["search_tomb_v316_yongling"]
        guard tomb.waitForExistence(timeout: 8) else { return XCTFail("王建永陵未显示在搜索结果中") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["陵寝与历史"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["四川省成都市金牛区，成都永陵博物馆。"].exists)
        assertReadingText("永陵为平地起建的陵墓", also: "二十四伎乐浮雕", in: app)
        shot("v316-yongling-tomb", app)
    }

    @MainActor func testV316FiveDynastiesChapterOpensRegionalReading() {
        let app = launch(enterFamily: false)
        let dynasty = app.buttons["dynasty_five_dynasties"]
        reach(dynasty, in: app, attempts: 14)
        dynasty.tap()
        let interpretation = app.buttons["dynastyInterpretation_five_dynasties"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        XCTAssertTrue(app.navigationBars["理解五代十国"].waitForExistence(timeout: 5))
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_fd-southern-states-908"]
        reach(chapter, in: app, attempts: 18)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v316_obj_jiangxi"]
        revealAboveTabBar(reading, in: app)
        shot("v316-five-dynasties-chapter", app)
        reading.tap()
        assertReadingText("卢光稠在909年归附淮南", also: "两边的职名", in: app)
    }

    @MainActor func testV315WeiboDistinguishesPeopleAndHouseholdsInTheSources() {
        let app = openSearchEvent("魏州牙军及家属遭杀", id: "v315_wei_families")
        XCTAssertTrue(app.staticTexts["天祐三年正月15—16日（906）"].exists)
        shot("v315-weibo-event", app)
        openEventGuide("v315_obj_wei_army", title: "魏博牙军之变为何波及数州与家属", in: app)
        assertReadingText("旧纪系己巳夜", also: "编年写八千家", in: app)
        assertReadingText("高唐城中兵民有大量死伤", also: "供给由魏博承担", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let old = app.buttons["source_v314_old"]
        revealAboveTabBar(old, in: app)
        XCTAssertTrue(old.label.contains("哀帝本纪"))
        shot("v315-weibo-sources", app)
    }

    @MainActor func testV315CangzhouLinksLunarRolloverAndReliefGrain() {
        let app = openSearchEvent("长芦围解，刘守文向退兵者求余粮", id: "v315_granary_relief")
        XCTAssertTrue(app.staticTexts["天祐三年闰十二月26日（907）"].exists)
        openEventGuide("v315_obj_cangzhou", title: "沧州围中怎样筹兵、运粮并等到解围", in: app)
        assertReadingText("置驿亭并准备酒饭", also: "持续多月", in: app)
        assertReadingText("刘守文请以余粮", also: "留下数囷", in: app)
        let profile = app.buttons["explore_t_dinghui_luzhou"]
        revealAboveTabBar(profile, in: app)
        shot("v315-cangzhou-grain", app)
        profile.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "丁会")
        shot("v315-dinghui-profile", app)
    }

    @MainActor func testV315Early908ArmyDecreePreservesKaipingYear() {
        let app = openSearchEvent("后梁诏许有军籍文记的逃兵归乡", id: "v315_release_soldiers")
        XCTAssertTrue(app.staticTexts["开平元年十一月29日（908）"].exists)
        assertReadingText("诏赦并准文面者归乡", also: "乡里也不敢收容", in: app)
        shot("v315-kaiping-winter", app)
    }

    @MainActor func testV315ImperialCityGateShowsTheTangAndLaterWallLayers() {
        let app = openSearchEvent("韩建移青州，王重师接京兆", id: "v315_changan_chiefs")
        openEventGuide("v315_obj_hanguang", title: "唐长安皇城含光门遗址", in: app)
        XCTAssertTrue(app.staticTexts["建筑与纪念"].waitForExistence(timeout: 5))
        assertReadingText("原有多条门道", also: "夯土墙", in: app)
        assertReadingText("只留东门道通行", also: "沿用原皇城南墙", in: app)
        assertReadingText("主要随明代扩筑定型", also: "清代维修和现代保护", in: app)
        shot("v315-hanguang-wall", app)
    }

    @MainActor func testV315AccessionAndCalendarChangeRemainSeparate() {
        let app = openSearchEvent("朱晃御大梁金祥殿，受册即位", id: "v315_enthrone")
        XCTAssertTrue(app.staticTexts["天祐四年四月18日（907）"].exists)
        shot("v315-liang-accession", app)
        openEventGuide("v315_obj_switch", title: "三月传位、四月登基与改元为何分开", in: app)
        assertReadingText("只书月日", also: "戊辰方见大赦改开平", in: app)
        assertReadingText("迁往曹州", also: "军士看守", in: app)
        shot("v315-switch-documents", app)
    }

    @MainActor func testV315LuoYinPoetryEditionIncludesCatalogueAndCourtDebate() {
        let app = openSearchEvent("罗隐劝钱镠起兵反对后梁", id: "v315_qian_invite")
        openEventGuide("v315_obj_edition", title: "宋临安陈宅书籍铺刻本《甲乙集》", in: app)
        XCTAssertTrue(app.staticTexts["典籍文书"].waitForExistence(timeout: 5))
        assertReadingText("第01071号", also: "黄丕烈跋", in: app)
        assertReadingText("907年的劝说见编年与传记", also: "他的诗作则留在刻印本中", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let catalogue = app.buttons["source_v315_rare"]
        revealAboveTabBar(catalogue, in: app)
        XCTAssertTrue(catalogue.label.contains("国家珍贵古籍名录"))
        shot("v315-luoyin-catalogue", app)
    }

    @MainActor func testV315TangChapterLeadsToTheDifferentCalendars() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_tang-liang-handoff-907"]
        reach(chapter, in: app, attempts: 23)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v315_obj_eras"]
        revealAboveTabBar(reading, in: app)
        shot("v315-tang-liang-guide", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["907年各地为什么用了不同年号"].waitForExistence(timeout: 8))
        assertReadingText("河东、凤翔、淮南仍用天祐", also: "西川用天复", in: app)
        assertReadingText("声称因朝命不通而承制封拜", also: "王建九月即帝位称大蜀", in: app)
        shot("v315-different-calendars", app)
    }

    @MainActor func testV314WhiteHorseSeparatesNamedDecreeAndChronicleCount() {
        let app = openSearchEvent("朝廷下七臣赐死诏", id: "v314_baima")
        XCTAssertTrue(app.staticTexts["天祐二年六月1日（905）"].exists)
        shot("v314-baima-event", app)
        openEventGuide("v314_obj_baima", title: "从太常任命到白马驿，洛阳朝班怎样被清洗", in: app)
        assertReadingText("整饬文武俸料", also: "贬官名录", in: app)
        assertReadingText("七名可以逐一核对", also: "没有随附全名册", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let chronicle = app.buttons["source_v314_chron"]
        revealAboveTabBar(chronicle, in: app)
        XCTAssertTrue(chronicle.label.contains("《资治通鉴》"))
        shot("v314-baima-source", app)
    }

    @MainActor func testV314SikongCollectionSeparatesEditionAndAttribution() {
        let app = openSearchEvent("司空图被召到洛阳", id: "v314_sikong")
        openEventGuide("v314_obj_collected", title: "南宋眉山刻本《司空表圣文集》", in: app)
        XCTAssertTrue(app.staticTexts["典籍文书"].waitForExistence(timeout: 5))
        assertReadingText("第01069号", also: "宋中期四川眉山刻", in: app)
        assertReadingText("长期题为司空图", also: "作者均有争论", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        shot("v314-sikong-edition", app)
        sources.tap()
        let catalogue = app.buttons["source_v314_rare"]
        revealAboveTabBar(catalogue, in: app)
        XCTAssertTrue(catalogue.label.contains("国家珍贵古籍"))
        shot("v314-sikong-catalogue", app)
    }

    @MainActor func testV314HelingSearchShowsBurialWithoutExactModernPin() {
        let app = launch(enterFamily: false)
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("唐昭宗和陵")
        let tomb = app.buttons["search_tomb_v314_heli_tomb"]
        guard tomb.waitForExistence(timeout: 8) else { return XCTFail("唐昭宗和陵未显示在搜索结果中") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["陵寝与历史"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["唐河南府缑氏县令兼掌和陵。今陵址有待考古资料互证。"].exists)
        assertReadingText("均记昭宗葬于和陵", also: "兼和陵台令", in: app)
        shot("v314-heling", app)
    }

    @MainActor func testV314RitualCancellationKeepsLunarAndCivilYears() {
        let app = openSearchEvent("郊礼改期之后终被罢停", id: "v314_cancel")
        XCTAssertTrue(app.staticTexts["天祐二年十二月27日（906）"].exists)
        openEventGuide("v314_obj_rites", title: "昭宗葬仪和哀帝郊祀为何走向不同", in: app)
        let heading = app.staticTexts["谁负责秋季郊祀的用具"]
        revealAboveTabBar(heading, in: app)
        assertReadingText("张文蔚、杨涉分掌祭器", also: "车辂与仪仗", in: app)
        shot("v314-ritual-materials", app)
        assertReadingText("原定十月，后来改十一月", also: "正式下诏罢郊", in: app)
    }

    @MainActor func testV314RegionalReadingShowsWhereTheZhaoBrothersWent() {
        let app = openSearchEvent("赵匡明退出江陵", id: "v314_jiang_move")
        XCTAssertTrue(app.staticTexts["天祐二年九月11日（905）"].exists)
        openEventGuide("v314_obj_xiangyang", title: "襄阳与江陵为什么在同一秋先后易手", in: app)
        assertReadingText("在阴谷口一带架浮梁", also: "襄阳城外迎战", in: app)
        assertReadingText("赵匡凝沿汉水转往广陵", also: "终于抵成都", in: app)
        let zhao = app.buttons["explore_t_zhaokuangming"]
        revealAboveTabBar(zhao, in: app)
        shot("v314-xiangyang-journeys", app)
        zhao.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "赵匡明")
        shot("v314-zhao-profile", app)
    }

    @MainActor func testV314TangChapterLeadsToTributeAndMilitarySupply() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        app.buttons["dynastyContents"].tap()
        let chapter = app.buttons["dynastyChapter_tang-aidi-regions-905"]
        reach(chapter, in: app, attempts: 22)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v314_obj_grain"]
        revealAboveTabBar(reading, in: app)
        shot("v314-tang-chapter", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["从福建停贡橄榄到淮上雨潦，军政如何支用物资"].waitForExistence(timeout: 8))
        assertReadingText("继续供进蜡面茶", also: "橄榄子", in: app)
        assertReadingText("未拿到冬服", also: "缺木材", in: app)
        shot("v314-tribute-and-supply", app)
    }

    @MainActor func testV313ForcedMigrationLinksResidentsAndTimberRoutes() {
        let app = openSearchEvent("长安士民被驱东迁", id: "v313_civilian_removal")
        XCTAssertTrue(app.staticTexts["天复四年正月22日（904）"].exists)
        openEventGuide("v313_obj_migration", title: "904年从长安迁洛阳，百姓与宫室怎么走", in: app)
        assertReadingText("老幼相连", also: "搬迁名册", in: app)
        assertReadingText("从渭河浮运", also: "河南河北诸镇调丁匠", in: app)
        shot("v313-migration-timber", app)
        assertReadingText("昭宗以何后新产", also: "谷水入洛", in: app)
        shot("v313-migration-route", app)
    }

    @MainActor func testV313LuoyangEntryConnectsPalaceGateAndChronicle() {
        let app = openSearchEvent("昭宗入洛受贺", id: "v313_enter_luo")
        XCTAssertTrue(app.staticTexts["天复四年闰四月10日（904）"].exists)
        shot("v313-luoyang-entry", app)
        openEventGuide("v216_obj_gate", title: "隋唐洛阳城应天门遗址", in: app)
        XCTAssertTrue(app.staticTexts["建筑与纪念"].waitForExistence(timeout: 5))
        assertReadingText("光政门赦天下", also: "应天门居中", in: app)
        shot("v313-luoyang-gate", app)
    }

    @MainActor func testV313GranaryDoesNotAttributeExcavatedGrainToRelocation() {
        let app = openSearchEvent("长安建筑被拆", id: "v313_floating_timber")
        openEventGuide("v313_obj_granary", title: "含嘉仓第160窖存谷物与底层结构", in: app)
        assertReadingText("记录仓窖事务的铭砖", also: "不同类型的材料", in: app)
        assertReadingText("第160窖的著录", also: "904年用于昭宗一行", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        shot("v313-granary-reading", app)
        sources.tap()
        let museum = app.buttons["source_v313_granary"]
        revealAboveTabBar(museum, in: app)
        XCTAssertTrue(museum.label.contains("中国国家博物馆"))
        shot("v313-granary-source", app)
    }

    @MainActor func testV313PingyuanPrincessShowsBothParents() {
        let app = openSearchEvent("昭宗女平原公主在凤翔成婚", id: "v313_princess_wedding")
        openEventGuide("v313_obj_return", title: "凤翔解围后，谁随昭宗回到长安", in: app)
        assertReadingText("昭宗回长安时", also: "公主仍在凤翔", in: app)
        let princess = app.buttons["explore_t_pingyuan_zhaozong"]
        revealAboveTabBar(princess, in: app)
        princess.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "平原公主")
        let relations = app.buttons["category_relationships"]
        revealAboveTabBar(relations, in: app)
        relations.tap()
        let father = app.buttons["parent_t_zhaozong"]
        let mother = app.buttons["parent_t_he_zhaozong"]
        revealAboveTabBar(father, in: app)
        XCTAssertTrue(father.label.contains("父亲"))
        revealAboveTabBar(mother, in: app)
        XCTAssertTrue(mother.label.contains("母亲"))
        shot("v313-pingyuan-family", app)
    }

    @MainActor func testV313YanzhouLinksFoodAndFamilyToLiuXun() {
        let app = openSearchEvent("兖州围中，葛从周母登城", id: "v313_yan_families")
        openEventGuide("v313_obj_yanzhou", title: "兖州守城时，家属、粮食和降书怎样处置", in: app)
        assertReadingText("请其母登城", also: "分衣食", in: app)
        assertReadingText("冬十月记刘鄩", also: "不同的月份写法", in: app)
        shot("v313-yanzhou-reading", app)
        let profile = app.buttons["explore_t_liuxun_yanzhou"]
        revealAboveTabBar(profile, in: app)
        profile.tap()
        let entry = app.buttons["articleEntry"]
        revealAboveTabBar(entry, in: app)
        entry.tap()
        let contents = app.buttons["articleContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        app.buttons["保住谁，送走谁"].tap()
        assertReadingText("部分妇人被送出", also: "照顾与强制", in: app)
        shot("v313-liuxun-long-read", app)
    }

    @MainActor func testV313EnthronementRetainsTheSeparateAugustDates() {
        let app = openSearchEvent("李柷即位，是为唐哀帝", id: "v313_enthroned")
        XCTAssertTrue(app.staticTexts["天祐元年八月15日（904）"].exists)
        shot("v313-aidi-enthronement", app)
        openEventGuide("v313_obj_luoyang", title: "洛阳入宫之后，唐廷怎样继续运转", in: app)
        assertReadingText("光政门赦天下", also: "九使", in: app)
        assertReadingText("先立为皇太子", also: "改名李柷", in: app)
        shot("v313-luoyang-handoff", app)
    }

    @MainActor func testV313TangChapterLeadsToJianglingReading() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-luoyang-and-yangtze-903-904"]
        reach(chapter, in: app, attempts: 22)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v313_obj_jiangling"]
        revealAboveTabBar(reading, in: app)
        shot("v313-tang-chapter", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["荆南舰船离开江陵后，家属和物资去了哪里"].waitForExistence(timeout: 8))
        assertReadingText("掠走居民和财物", also: "船队的溃败", in: app)
        shot("v313-jiangling-reading", app)
    }

    @MainActor func testV312SaltGuideKeepsRecordedQuotaAndProductionSeparate() {
        let app = openSearchEvent("朱全忠奏请把河中岁贡盐从三千车增到五千", id: "v312_salt_quota")
        openEventGuide("v312_obj_salt", title: "河中易手之后，两池的贡盐怎样改变", in: app)
        assertReadingText("安邑、解县有五池", also: "京师供应池盐", in: app)
        assertReadingText("请增二千为五千", also: "实际产量", in: app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        shot("v312-salt-quota", app)
        sources.tap()
        let old = app.buttons["source_v312_old"]
        revealAboveTabBar(old, in: app)
        XCTAssertTrue(old.label.contains("《旧唐书》"))
        shot("v312-salt-source", app)
    }

    @MainActor func testV312FengxiangGuideLinksWinterFlightToTheSiege() {
        let app = openSearchEvent("冬至出长安，昭宗当晚宿鄠县", id: "v312_leave")
        XCTAssertTrue(app.staticTexts["天复元年十一月4日（编年）（901）"].exists)
        openEventGuide("v312_obj_move", title: "冬至离开长安，昭宗怎样被带到凤翔", in: app)
        assertReadingText("躲进开化坊崔宅", also: "纸衣、布襦", in: app)
        assertReadingText("当晚宿鄠县", also: "岐山至凤翔", in: app)
        shot("v312-fengxiang-flight", app)
        app.navigationBars.buttons.firstMatch.tap()
        openEventGuide("v312_obj_siege", title: "凤翔围城为什么由粮道打到居民的饭桌", in: app)
        assertReadingText("卖御衣及皇子衣物", also: "割城外草", in: app)
        shot("v312-fengxiang-food", app)
    }

    @MainActor func testV312MemoirGuideShowsTransmissionAndRefusal() {
        let app = openSearchEvent("韩偓拒草韦贻范起复制", id: "v312_refuse")
        openEventGuide("v312_obj_memoir", title: "《金銮密记》所录的凤翔宫廷见闻", in: app)
        XCTAssertTrue(app.staticTexts["典籍文书"].waitForExistence(timeout: 5))
        assertReadingText("《说郛》本", also: "凤翔见闻", in: app)
        assertReadingText("后出丛书及辑录", also: "手写原稿", in: app)
        let portrait = app.buttons["explore_t_hanwo"]
        revealAboveTabBar(portrait, in: app)
        shot("v312-hanwo-memoir", app)
        portrait.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "韩偓")
        let entry = app.buttons["articleEntry"]
        revealAboveTabBar(entry, in: app)
        entry.tap()
        let contents = app.buttons["articleContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        app.buttons["为何在凤翔拒绝起草任命"].tap()
        assertReadingText("拒草白麻制书", also: "姚洎", in: app)
        shot("v312-hanwo-long-read", app)
    }

    @MainActor func testV312YijinArchaeologyDistinguishesTheDitchFromRecordedLabour() {
        let app = openSearchEvent("衣锦城军士治沟洫", id: "v312_labour")
        openEventGuide("v312_obj_yijin", title: "临安衣锦城城墙与排水遗址", in: app)
        XCTAssertTrue(app.staticTexts["建筑与纪念"].waitForExistence(timeout: 5))
        assertReadingText("南城门一门三道", also: "五代至北宋", in: app)
        assertReadingText("徐绾率军士治沟洫", also: "逐一对应", in: app)
        shot("v312-yijin-archaeology", app)
    }

    @MainActor func testV312HangzhouGuideLinksQianYuanliaoToHisFather() {
        let app = openSearchEvent("顾全武携钱氏子赴广陵", id: "v312_guangling")
        openEventGuide("v312_obj_hangzhou", title: "衣锦城的沟渠军役怎样演成杭州兵变", in: app)
        assertReadingText("钱元璙", also: "钱传瓘随至宣州", in: app)
        let portrait = app.buttons["explore_fd_wy_yuanliao"]
        revealAboveTabBar(portrait, in: app)
        portrait.tap()
        let relations = app.buttons["category_relationships"]
        revealAboveTabBar(relations, in: app)
        relations.tap()
        let father = app.buttons["parent_fd_wy_qianliu"]
        XCTAssertTrue(father.waitForExistence(timeout: 5))
        XCTAssertTrue(father.label.contains("父亲"))
        shot("v312-qian-yuanliao-family", app)
    }

    @MainActor func testV312QinghaiSuccessionKeepsRegnalAndCivilYears() {
        let app = openSearchEvent("徐彦若遗表荐刘隐知清海留后", id: "v312_yin_power")
        XCTAssertTrue(app.staticTexts["天复元年十二月（编年）（902）"].exists)
        openEventGuide("v312_obj_qinghai", title: "清海的军府换帅，谁来接住广州", in: app)
        assertReadingText("徐彦若去世列在天复元年十二月", also: "902年初", in: app)
        assertReadingText("江水上涨、粮运难继", also: "虔州军又来援", in: app)
        shot("v312-qinghai-succession", app)
    }

    @MainActor func testV312TangChapterLeadsToGrainBoats() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-tianfu-southern-networks"]
        reach(chapter, in: app, attempts: 20)
        chapter.tap()
        let boats = app.buttons["dynastyReading_v312_obj_boats"]
        revealAboveTabBar(boats, in: app)
        shot("v312-tang-chapter", app)
        boats.tap()
        XCTAssertTrue(app.staticTexts["江淮的舟师与粮船为什么需要不同船只"].waitForExistence(timeout: 8))
        assertReadingText("芦苇淤塞", also: "小船先把粮送到", in: app)
        shot("v312-grain-boats", app)
    }

    @MainActor func testV311PalaceGuideDistinguishesRegencyFromEnthronement() {
        let app = openSearchEvent("禁军入宫，百官被迫请太子监国", id: "v311_palace_gate")
        XCTAssertTrue(app.staticTexts["光化三年十一月6日（编年）（900）"].exists)
        openEventGuide("v311_obj_coup", title: "从太子监国到少阳院幽禁，宫门里发生了什么", in: app)
        assertReadingText("凿墙送食", also: "冬日衣被缺乏", in: app)
        let decree = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "辛卯矫诏")).firstMatch
        revealAboveTabBar(decree, in: app)
        XCTAssertTrue(decree.label.contains("甲午再载即位"))
        XCTAssertTrue(decree.label.hasSuffix("采取的日序。"))
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        shot("v311-palace-sources-entry", app)
    }

    @MainActor func testV311RestorationKeepsNewYearAndMonthlyUncertainty() {
        let app = openSearchEvent("昭宗走出少阳院", id: "v311_restored")
        XCTAssertTrue(app.staticTexts["天复元年正月1—2日（史载异日）（901）"].exists)
        openEventGuide("v311_obj_restore", title: "谁在安福门起兵，谁又迎昭宗出院", in: app)
        assertReadingText("癸未夜攻中尉", also: "新纪作乙酉", in: app)
        let portrait = app.buttons["explore_t_sun_dezhao"]
        revealAboveTabBar(portrait, in: app)
        shot("v311-restoration-people", app)
        portrait.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "孙德昭")
    }

    @MainActor func testV311NeihuangGuideConnectsLiuShouwenToHisFather() {
        let app = openSearchEvent("内黄伏兵出击，刘守文败退", id: "v311_neihuang")
        openEventGuide("v311_obj_wei", title: "贝州屠杀以后，魏州怎样守住", in: app)
        assertReadingText("李思安", also: "张存敬", in: app)
        let portrait = app.buttons["explore_t_liu_shouwen"]
        revealAboveTabBar(portrait, in: app)
        portrait.tap()
        let relations = app.buttons["category_relationships"]
        revealAboveTabBar(relations, in: app)
        relations.tap()
        let father = app.buttons["parent_t_liurengong"]
        XCTAssertTrue(father.waitForExistence(timeout: 5))
        XCTAssertTrue(father.label.contains("父亲"))
        shot("v311-shouwen-family", app)
    }

    @MainActor func testV311DingzhouLinksWangChuzhiToMuseumEvidence() {
        let app = openSearchEvent("沙河失利，王郜出奔", id: "v311_ding")
        openEventGuide("v311_obj_warrior", title: "王处直墓彩绘浮雕武士石刻", in: app)
        XCTAssertTrue(app.staticTexts["器物"].waitForExistence(timeout: 5))
        assertReadingText("墓葬年代进入五代", also: "唐末已任义武军帅", in: app)
        shot("v311-wang-chuzhi-warrior", app)
        let sources = app.buttons["资料与出处"]
        revealAboveTabBar(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v311_warrior"]
        revealAboveTabBar(museum, in: app)
        XCTAssertTrue(museum.label.contains("中国国家博物馆"))
        shot("v311-wang-chuzhi-museum", app)
    }

    @MainActor func testV311QiantangFloodLinksToDatedSeaWall() {
        let app = openSearchEvent("新纪记浙江溢", id: "v311_qiantang_overflow")
        openEventGuide("v311_obj_sea_wall", title: "五代吴越钱氏捍海塘遗址", in: app)
        XCTAssertTrue(app.staticTexts["建筑与纪念"].waitForExistence(timeout: 5))
        assertReadingText("900年七月", also: "910", in: app)
        assertReadingText("多排滉柱", also: "填石竹笼", in: app)
        shot("v311-sea-wall", app)
    }

    @MainActor func testV311TangChapterReadsGuiyiAppointment() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-guanghua-court-and-south"]
        reach(chapter, in: app, attempts: 18)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v311_obj_dunhuang"]
        revealAboveTabBar(reading, in: app)
        shot("v311-tang-chapter-links", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["归义军节度的制书写了哪些地方"].waitForExistence(timeout: 8))
        assertReadingText("瓜、沙、伊、西", also: "实际出兵", in: app)
        shot("v311-guiyi-appointment", app)
    }

    @MainActor func testV310HuazhouGuideDistinguishesDetentionsAndKillings() {
        let app = openSearchEvent("韩建矫制围十六宅", id: "v310_shidi")
        openEventGuide("v310_obj_guards", title: "华州驻跸期间，昭宗怎样失去亲军", in: app)
        assertReadingText("甲兵交韩建", also: "大云桥", in: app)
        assertReadingText("石堤谷杀害", also: "《新唐书》本纪列九位", in: app)
        shot("v310-huazhou-accounts", app)
    }

    @MainActor func testV310HeirGuideOpensBothParents() {
        let app = openSearchEvent("德王祐受立为太子", id: "v310_heir")
        openEventGuide("v310_obj_heir", title: "德王入东宫和何氏立后，史书各记何时", in: app)
        assertReadingText("897年十一月", also: "898年四月", in: app)
        let portrait = app.buttons["explore_t_dewang_yu"]
        revealAboveTabBar(portrait, in: app)
        portrait.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "李裕")
        let relations = app.buttons["category_relationships"]
        revealAboveTabBar(relations, in: app)
        relations.tap()
        let mother = app.buttons["parent_t_he_zhaozong"]
        XCTAssertTrue(mother.waitForExistence(timeout: 5))
        XCTAssertTrue(mother.label.contains("母"))
        XCTAssertTrue(app.buttons["parent_t_zhaozong"].exists)
        shot("v310-heir-parents", app)
        mother.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "何皇后")
    }

    @MainActor func testV310QingkouLinksToLaterCanalArchaeology() {
        let app = openSearchEvent("清口战败，庞师古身亡", id: "v310_qingkou")
        openEventGuide("v310_obj_canal", title: "清口枢纽明清水工遗址", in: app)
        assertReadingText("顺黄坝、天妃坝", also: "明清", in: app)
        assertReadingText("营寨位置", also: "保留证据的范围", in: app)
        shot("v310-qingkou-archaeology", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v310_canal"]
        revealAboveTabBar(museum, in: app)
        XCTAssertTrue(museum.label.contains("大运河博物馆"))
        shot("v310-qingkou-museum-source", app)
    }

    @MainActor func testV310SuzhouExchangeKeepsRegnalAndCivilYears() {
        let app = openSearchEvent("杨行密以成及等换回魏约等", id: "v310_exchange")
        XCTAssertTrue(app.staticTexts["光化元年十二月（编年）（899）"].exists)
        openEventGuide("v310_obj_suzhou", title: "苏州和昆山如何先后易手", in: app)
        assertReadingText("秦裴仍守昆山", also: "城坏粮尽", in: app)
        assertReadingText("钱镠同意", also: "西历899年", in: app)
        shot("v310-suzhou-exchange", app)
    }

    @MainActor func testV310QiyunPoemSeparatesTextFromPerformance() {
        let app = openSearchEvent("齐云楼西望长安", id: "v310_pusa")
        XCTAssertTrue(app.staticTexts["乾宁四年七月1日（旧纪）（897）"].exists)
        openEventGuide("v310_obj_pusa", title: "齐云楼所唱《菩萨蛮》的史籍传本", in: app)
        XCTAssertTrue(app.staticTexts["典籍文书"].waitForExistence(timeout: 5))
        assertReadingText("录末章", also: "旧纪", in: app)
        assertReadingText("唐代手稿", also: "完整曲调", in: app)
        shot("v310-qiyun-poem", app)
    }

    @MainActor func testV310ReturnGuideKeepsThreeSeparateActions() {
        let app = openSearchEvent("长安大赦，改元光化", id: "v310_return_era")
        XCTAssertTrue(app.staticTexts["光化元年八月27日（编年）（898）"].exists)
        openEventGuide("v310_obj_palaces", title: "昭宗如何返回长安，修宫的人和材料从哪里来", in: app)
        assertReadingText("蔡敬思督工", also: "工材", in: app)
        assertReadingText("己未发华州", also: "甲子大赦", in: app)
        shot("v310-return-to-capital", app)
    }

    @MainActor func testV309HezhongSuccessionLeadsToTheAdoptiveFather() {
        let app = openSearchEvent("王重盈卒，河中军推王珂为留后", id: "v309_hezhong_loss")
        openEventGuide("v309_obj_hezhong_succession", title: "河中军府为什么出现三套继任人选", in: app)
        assertReadingText("王重简之子", also: "出继生叔王重荣", in: app)
        assertReadingText("授宰相崔胤河中", also: "王珙入河中", in: app)
        let portrait = app.buttons["explore_t_wangke_hezhong"]
        revealAboveTabBar(portrait, in: app)
        portrait.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "王珂")
        let relations = app.buttons["category_relationships"]
        revealAboveTabBar(relations, in: app)
        relations.tap()
        let father = app.buttons["parent_t_wangchongrong"]
        XCTAssertTrue(father.waitForExistence(timeout: 5))
        XCTAssertTrue(father.label.contains("嗣父"))
        shot("v309-hezhong-adoptive-father", app)
    }

    @MainActor func testV309HuazhouDistinguishesDepartureMeetingAndArrival() {
        let app = openSearchEvent("昭宗至华州，以州府署为行宫", id: "v309_huazhou")
        XCTAssertTrue(app.staticTexts["乾宁三年七月17日（编年）（896）"].exists)
        openEventGuide("v309_obj_huazhou", title: "从预备赴河东到驻华州，昭宗在哪改了路", in: app)
        assertReadingText("富平见韩建", also: "又经下邽到州", in: app)
        assertReadingText("龙兴寺", also: "府署", in: app)
        shot("v309-huazhou-route", app)
    }

    @MainActor func testV309YuezhouKeepsTheGateSealAndDeathAccountsSeparate() {
        let app = openSearchEvent("董昌押送途中身亡", id: "v309_dong_death")
        XCTAssertTrue(app.staticTexts["乾宁三年五月19日（编年）（896）"].exists)
        openEventGuide("v309_obj_yuezhou", title: "越州先破外郭，董昌后来死在何处", in: app)
        assertReadingText("次晨乙未夺外郭", also: "戊戌才受骗交出牌印", in: app)
        assertReadingText("吴越世家作投水而死", also: "钱镠发库物犒军", in: app)
        shot("v309-yuezhou-variants", app)
    }

    @MainActor func testV309RefugeesAndEmergencyAdministrationReadTogether() {
        let app = openSearchEvent("昭宗出启夏门，京师民众随行避兵", id: "v309_refugees")
        XCTAssertTrue(app.staticTexts["乾宁二年七月6日（编年）（895）"].exists)
        openEventGuide("v309_obj_shicheng", title: "昭宗到莎城、石门时，百官与百姓在哪里", in: app)
        assertReadingText("途中遇酷暑和夜间劫掠", also: "未留下逐户清册", in: app)
        assertReadingText("皇帝暂寓尚书省", also: "官员缺少朝服和车马", in: app)
        shot("v309-shicheng-civilians", app)
    }

    @MainActor func testV309JinWangDateKeepsTheLunarYearWhileSortingIn896() {
        let app = openSearchEvent("李克用进封晋王", id: "v309_jin_wang")
        XCTAssertTrue(app.staticTexts["乾宁二年十二月13日（编年）（896）"].exists)
        openEventGuide("v309_obj_weibei", title: "李克用勤王后为何没有接着进攻凤翔", in: app)
        assertReadingText("李克用事后仍主张讨凤翔", also: "没有继续准其进讨", in: app)
        shot("v309-jin-wang-year-boundary", app)
    }

    @MainActor func testV309HuazhouTemporaryTempleCarriesInto897() {
        let app = openSearchEvent("太常礼院请在华州暂立行庙", id: "v309_provisional_temple")
        XCTAssertTrue(app.staticTexts["乾宁三年十二月（旧纪）（897）"].exists)
        openEventGuide("v309_obj_huiyao", title: "从尚书省寓居到华州行庙，典礼如何接续", in: app)
        assertReadingText("太常礼院奏请暂设行庙", also: "西历897年初", in: app)
        shot("v309-huazhou-temporary-temple", app)
    }

    @MainActor func testV308TangJingfuChapterOpensTheWangChaoTomb() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-jingfu-jianghuai-and-coast"]
        reach(chapter, in: app, attempts: 14)
        chapter.tap()
        let tomb = app.buttons["dynastyReading_v308_obj_wang_tomb"]
        revealAboveTabBar(tomb, in: app)
        shot("v308-tang-coastal-readings", app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["建筑与纪念"].waitForExistence(timeout: 5))
        assertReadingText("盘龙村一带", also: "墓址有据", in: app)
        assertReadingText("攒尖顶", also: "莲花纹", in: app)
        shot("v308-wang-chao-tomb", app)
    }

    @MainActor func testV308FuzhouCaptureAndLaterAppointmentLinkTheBiography() {
        let app = openSearchEvent("朝廷任王潮为福建观察使", id: "v308_fujian_observer")
        XCTAssertTrue(app.staticTexts["景福二年十月4日（编年）（893）"].exists)
        openEventGuide("v308_obj_fuzhou", title: "王潮如何从泉州转入福州", in: app)
        assertReadingText("五月城中粮尽", also: "次日辛丑", in: app)
        assertReadingText("当年十月才任命", also: "福建观察使", in: app)
        shot("v308-fuzhou-chronology", app)
        let person = app.buttons["explore_t_wangchao"]
        revealAboveTabBar(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "王潮")
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["王潮怎样从南下军人做到福建观察使"].exists)
        shot("v308-wang-chao-longread", app)
    }

    @MainActor func testV308PengzhouRestoresTradeOutsideTheSiege() {
        let app = openSearchEvent("九陇行县招抚居民", id: "v308_hemp")
        openEventGuide("v308_obj_peng", title: "彭州围城时，百姓怎样从山中归田", in: app)
        assertReadingText("临时迁设的九陇行县", also: "辨认亲属", in: app)
        assertReadingText("先前浸沤的麻", also: "城里另外留有饥馑", in: app)
        shot("v308-pengzhou-resettlement", app)
    }

    @MainActor func testV308XingyuanRetainsTheDifferentRecordedDates() {
        let app = openSearchEvent("李茂贞攻入兴元", id: "v308_xingyuan_fall")
        openEventGuide("v308_obj_xingyuan", title: "兴元失守与杨复恭遇害为何有两套编年", in: app)
        assertReadingText("八月辛丑", also: "十一月辛丑", in: app)
        assertReadingText("乾元被获", also: "仅杨守亮送京", in: app)
        shot("v308-xingyuan-variants", app)
    }

    @MainActor func testV308IntercalaryMonthAndCrossYearHaveReadableLabels() {
        let app = openSearchEvent("武胜防御使钱镠任苏杭观察使", id: "v308_su_hang")
        XCTAssertTrue(app.staticTexts["景福二年闰五月（编年）（893）"].exists)
        openEventGuide("v308_obj_calendar_guide", title: "边冈的新历如何进入唐廷", in: app)
        assertReadingText("普通五月之后", also: "才到六月", in: app)
        assertReadingText("景福二年腊月整月", also: "895年", in: app)
        shot("v308-almanac-and-intercalation", app)
        let later = openSearchEvent("李克用至幽州", id: "v308_youzhou_taken")
        XCTAssertTrue(later.staticTexts["乾宁元年十二月28日（编年）（895）"].exists)
        shot("v308-youzhou-civil-year", later)
    }

    @MainActor func testV308QiTombDistinguishesTheArchaeologyAndDisplay() {
        let app = openSearchEvent("徐彦若获授凤翔，李茂贞拒绝交镇", id: "v308_replace_qi")
        openEventGuide("v308_obj_qi_tomb", title: "宝鸡李茂贞墓与神道石像生", in: app)
        assertReadingText("出土石像生二十一尊", also: "后配复制品", in: app)
        assertReadingText("发掘时两墓墓道均无壁画", also: "今天墓道壁画后绘", in: app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let catalog = app.buttons["source_v308_tomb_qi"]
        revealAboveTabBar(catalog, in: app)
        XCTAssertTrue(catalog.label.contains("宝鸡市文物局"))
        XCTAssertTrue(app.staticTexts["sourceKind_v308_tomb_qi"].label.contains("wwj.baoji.gov.cn"))
        shot("v308-qi-tomb-provenance", app)
    }

    @MainActor func testV307SunKuiCommissionLinksToTheBiography() {
        let app = openSearchEvent("孙揆赴昭义途中被李存孝截获", id: "v307_sun_kui")
        let person = app.buttons["explore_t_sunkui"]
        revealAboveTabBar(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "孙揆")
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["孙揆从长安监刑到未能赴任昭义"].exists)
        let contents = app.buttons["articleContents"]
        contents.tap()
        let chapter = app.buttons.matching(NSPredicate(format: "label CONTAINS %@", "什么时候适合称他昭义节度")).firstMatch
        reach(chapter, in: app)
        chapter.tap()
        assertReadingText("未能在潞州行使军政权", also: "仍奉朝命", in: app)
        shot("v307-sun-kui-unfulfilled-assignment", app)
    }

    @MainActor func testV307TangChapterSeparatesDunhuangTextAndCave() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-longji-dashun-and-chengdu"]
        reach(chapter, in: app, attempts: 12)
        chapter.tap()
        let manuscript = app.buttons["dynastyReading_v307_obj_epitaph"]
        revealAboveTabBar(manuscript, in: app)
        shot("v307-tang-dunhuang-reading-links", app)
        manuscript.tap()
        XCTAssertTrue(app.staticTexts["典籍文书"].waitForExistence(timeout: 5))
        assertReadingText("正面可见《大智度论》", also: "纸背另有赞、墓志", in: app)
        assertReadingText("二月二十二日（890）", also: "写卷的抄成时间", in: app)
        shot("v307-zhang-manuscript", app)
        app.navigationBars.buttons.firstMatch.tap()
        let cave = app.buttons["dynastyReading_v307_obj_cave94"]
        revealAboveTabBar(cave, in: app)
        cave.tap()
        XCTAssertTrue(app.staticTexts["建筑与纪念"].waitForExistence(timeout: 5))
        assertReadingText("宋代重绘", also: "清代重修", in: app)
        shot("v307-mogao-94", app)
    }

    @MainActor func testV307HedongOrderLeadsToZhangJunBiography() {
        let app = openSearchEvent("昭宗命张濬统军讨河东", id: "v307_policy")
        openEventGuide("v307_obj_hedong", title: "讨河东的诏令为何没能集齐诸镇", in: app)
        assertReadingText("张濬和孔纬支持用兵", also: "刘崇望及杨复恭", in: app)
        assertReadingText("魏博与成德没有", also: "次年唐廷复李克用官爵", in: app)
        shot("v307-hedong-coalition", app)
        let person = app.buttons["explore_t_zhangjun_zhaozong"]
        revealAboveTabBar(person, in: app)
        person.tap()
        XCTAssertEqual(app.staticTexts["personName"].label, "张濬")
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["张濬为何力主出师河东"].exists)
        shot("v307-zhang-jun-longread", app)
    }

    @MainActor func testV307ChengduGrainAndTransferHaveSeparateReadings() {
        let app = openSearchEvent("围城缺粮，成都私贩以小筒量米", id: "v307_rice")
        openEventGuide("v307_obj_chengdu", title: "成都围城时，百姓怎样买到米", in: app)
        assertReadingText("设征督院", also: "从富民中籍取财物", in: app)
        assertReadingText("贩米入成都", also: "韦昭度与陈敬瑄分别表示不禁", in: app)
        shot("v307-chengdu-grain", app)
        let transfer = openSearchEvent("王建入成都，自称西川留后", id: "v307_enter_chengdu")
        XCTAssertTrue(transfer.staticTexts["大顺二年八月26日（编年）（891）"].exists)
        openEventGuide("v307_obj_hand", title: "从交印到入城，王建何时领西川", in: transfer)
        assertReadingText("辛丑交印", also: "十月正式授王建西川节度使", in: transfer)
        shot("v307-chengdu-handoff", transfer)
    }

    @MainActor func testV307XuWenPorridgeAndLaterYangzhouReliefStayDistinct() {
        let app = openSearchEvent("徐温据宣州米囷煮粥救饥", id: "v307_porridge")
        openEventGuide("v307_obj_porridge", title: "宣州粮尽之后，徐温为何守着米囷", in: app)
        assertReadingText("889年这场围城", also: "887年杨行密围广陵", in: app)
        assertReadingText("徐温守米囷", also: "没有给出一户分到多少", in: app)
        assertReadingText("张训、李德诚", also: "给泗州军", in: app)
        shot("v307-xu-wen-relief", app)
    }

    @MainActor func testV307GuardConflictsPreserveTheCrossYearAndTwoLocations() {
        let app = openSearchEvent("李顺节在宫门附近遇害，永宁坊遭掠", id: "v307_shun_end")
        XCTAssertTrue(app.staticTexts["大顺二年十二月12日（编年）（892）"].exists)
        openEventGuide("v307_obj_guards", title: "禁军内争怎样波及长安坊市", in: app)
        assertReadingText("刘崇望说服", also: "两市的掠夺被阻", in: app)
        assertReadingText("永宁坊纵掠", also: "李顺节死讯之后", in: app)
        shot("v307-changan-markets", app)
    }

    @MainActor func testV307DunhuangEpitaphPointsToCataloguedPaper() {
        let app = openSearchEvent("敦煌墓志记张淮深卒日", id: "v307_huai_death")
        XCTAssertTrue(app.staticTexts["大顺元年二月22日（墓志）（890）"].exists)
        openEventGuide("v307_obj_epitaph", title: "敦煌纸背上的《张淮深墓志铭》", in: app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let scan = app.buttons["source_v307_epitaph"]
        revealAboveTabBar(scan, in: app)
        XCTAssertTrue(scan.label.contains("P.2913 纸背墨书影像"))
        XCTAssertTrue(app.staticTexts["sourceKind_v307_epitaph"].label.contains("图像与档案"))
        shot("v307-epitaph-provenance", app)
    }

    @MainActor func testV306TangChapterShowsBothDatesForJianzhen() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-xingyuan-jianzhen-and-wende"]
        reach(chapter, in: app)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v306_obj_jianzheng"]
        revealAboveTabBar(reading, in: app)
        shot("v306-tang-readings", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["历史专题"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["建贞改元为什么有两种记法"].exists)
        assertReadingText("五月庚辰", also: "冬十月", in: app)
        shot("v306-jianzhen-variants", app)
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(reading.isHittable)
    }

    @MainActor func testV306GrainRequisitionLinksToDuBiography() {
        let app = openSearchEvent("兴元诏调河中谷十五万斛", id: "v306_grain_order")
        XCTAssertTrue(app.staticTexts["相关阅读"].exists)
        openEventGuide("v306_obj_courtfinance", title: "兴元行在为何等不到河中的粮", in: app)
        assertReadingText("十五万斛是诏命数量", also: "王重荣以田令孜未被诛为由拒绝", in: app)
        assertReadingText("王重荣转而献绢十万匹", also: "前一笔被拒的军谷", in: app)
        shot("v306-xingyuan-grain", app)
        let person = app.buttons["explore_t_durangneng"]
        revealAboveTabBar(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "杜让能")
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["杜让能在兴元如何维持朝廷运转"].exists)
        shot("v306-du-rangneng-longread", app)
    }

    @MainActor func testV306WinterRiotRetainsCivilYearAndCalendarVariants() {
        let app = openSearchEvent("王行瑜自凤州回长安，杀朱玫", id: "v306_reversal")
        XCTAssertTrue(app.staticTexts["光启二年十二月（甲寅或辛酉）（887）"].exists)
        openEventGuide("v306_obj_reckoning", title: "朱玫败亡后，兴元怎样处置襄王旧臣", in: app)
        assertReadingText("旧纪说辛酉", also: "公历为887年1月", in: app)
        assertReadingText("殷盈孙以宗室礼法为由反对", also: "就地收葬", in: app)
        shot("v306-winter-riot-and-rites", app)
    }

    @MainActor func testV306GuanglingFamineShowsExchangeAndForcedMigration() {
        let app = openSearchEvent("海陵兵民被令迁往广陵", id: "v306_hailing")
        openEventGuide("v306_obj_yangzhou", title: "广陵围城时，城里的粮从哪里来", in: app)
        assertReadingText("犀带换米、锦衾换糠", also: "不同场景", in: app)
        assertReadingText("运西寨米救济", also: "命令带有强制意味", in: app)
        shot("v306-guangling-food-and-resettlement", app)
    }

    @MainActor func testV306WendeHandoffRetainsNamedSources() {
        let app = openSearchEvent("寿王李杰受立为皇太弟", id: "v306_crown")
        openEventGuide("v306_obj_succession", title: "寿王监国、僖宗去世和昭宗即位", in: app)
        assertReadingText("三月六日立皇太弟、八日柩前即位", also: "即三月九日", in: app)
        assertReadingText("吉王李保", also: "杨复恭则力主由寿王接掌", in: app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let biography = app.buttons["source_v306_successor"]
        revealAboveTabBar(biography, in: app)
        XCTAssertTrue(biography.label.contains("昭宗本纪"))
        shot("v306-wende-source-end", app)
    }

    @MainActor func testV306CollectionSeparatesTopicsAndJadeRecord() {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let heritage = app.tabBars.buttons["遗珍"]
        XCTAssertTrue(heritage.waitForExistence(timeout: 10))
        heritage.tap()
        let topics = app.buttons["collectionCategory_topics"]
        revealAboveTabBar(topics, in: app)
        shot("v306-tang-collection-categories", app)
        topics.tap()
        let guide = app.buttons["artifact_v305_obj_capital"]
        reach(guide, in: app)
        XCTAssertLessThan(guide.frame.maxY, app.tabBars.firstMatch.frame.minY)
        guide.tap()
        XCTAssertTrue(app.staticTexts["历史专题"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["长安收复后，居民何时能回来"].exists)
        shot("v306-reclassified-changan-topic", app)
        app.navigationBars.buttons.firstMatch.tap()
        app.navigationBars.buttons.firstMatch.tap()
        let texts = app.buttons["collectionCategory_texts"]
        reach(texts, in: app)
        texts.tap()
        XCTAssertTrue(app.navigationBars["典籍文书"].waitForExistence(timeout: 5))
        XCTAssertFalse(app.buttons["artifact_v305_obj_capital"].exists)
    }

    @MainActor func testV306JinglingTombAndJadeReadingRetainBurialVariants() {
        let app = openSearchEvent("僖宗葬靖陵，下葬月次有异记", id: "v306_burial")
        openEventGuide("v306_obj_jade", title: "靖陵出土的哀册玉残片", in: app)
        XCTAssertTrue(app.staticTexts["典籍文书"].exists)
        assertReadingText("十月辛卯", also: "文德元年十二月", in: app)
        assertReadingText("1995年经批准发掘", also: "哀册玉残片", in: app)
        shot("v306-jingling-jade", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let newHistory = app.buttons["source_v306_new"]
        revealAboveTabBar(newHistory, in: app)
        XCTAssertTrue(newHistory.label.contains("《新唐书》卷十·昭宗本纪"))
        shot("v306-jingling-sources", app)
        app.tabBars.buttons["遗珍"].tap()
        let category = app.buttons["collectionCategory_tombs"]
        revealAboveTabBar(category, in: app)
        category.tap()
        let tomb = app.buttons["v306_jingling_tomb"]
        revealAboveTabBar(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["靖陵"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["陕西省咸阳市乾县南陵村一带"].exists)
        shot("v306-jingling-tomb", app)
    }

    @MainActor func testV305TangChapterOpensDunhuangPoem() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-zhonghe-recovery-and-guangqi"]
        reach(chapter, in: app)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v305_obj_poem"]
        revealAboveTabBar(reading, in: app)
        shot("v305-tang-readings", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["《秦妇吟》敦煌写本"].waitForExistence(timeout: 5))
        assertReadingText("中和癸卯春三月", also: "秦地的女子", in: app)
        assertReadingText("天复五年乙丑", also: "张龟", in: app)
        assertReadingText("P.2700末残", also: "P.3381保存较完整", in: app)
        shot("v305-dunhuang-poem", app)
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(reading.isHittable)
    }

    @MainActor func testV305ReturnEdictKeepsManuscriptDateAndArchive() {
        let app = openSearchEvent("还京大赦，改中和五年", id: "v305_guangqi")
        XCTAssertTrue(app.staticTexts["中和五年三月14日（885）"].exists)
        openEventGuide("v305_obj_edict", title: "敦煌写本中的僖宗还京大赦诏", in: app)
        assertReadingText("P.2696出自莫高窟藏经洞", also: "模糊朱印", in: app)
        assertReadingText("己巳正是十四日", also: "中和五年", in: app)
        shot("v305-return-edict", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let archive = app.buttons["source_v305_edict_archive"]
        revealAboveTabBar(archive, in: app)
        XCTAssertTrue(archive.label.contains("数字藏经洞"))
        XCTAssertTrue(app.staticTexts["sourceKind_v305_edict_archive"].label.contains("图像与档案"))
        let catalog = app.buttons["source_v305_catalog"]
        revealAboveTabBar(catalog, in: app)
        XCTAssertTrue(catalog.label.contains("国际敦煌项目"))
        shot("v305-dunhuang-archives", app)
    }

    @MainActor func testV305ChenSiegeLeadsToZhaoBiography() {
        let app = openSearchEvent("黄巢与秦宗权合兵围陈州", id: "v305_chen_siege")
        openEventGuide("v305_obj_city_siege", title: "陈州如何支撑近三百日的围困", in: app)
        assertReadingText("近郊有资粮的居民入城", also: "编年所写六十里", in: app)
        assertReadingText("884年四月诸军攻太康和西华", also: "陈州方解围", in: app)
        shot("v305-chen-siege", app)
        let person = app.buttons["explore_t_zhaochou"]
        revealAboveTabBar(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "赵犨")
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["赵犨守陈州时如何安置人和粮"].exists)
        shot("v305-zhao-chou-longread", app)
    }

    @MainActor func testV305HuangChaoAccountsKeepDeathAndPresentationSeparate() {
        let app = openSearchEvent("黄巢在狼虎谷败亡", id: "v305_wolf_valley")
        openEventGuide("v305_obj_death", title: "黄巢死于狼虎谷，史书为何有异记", in: app)
        assertReadingText("黄巢先自刎未死", also: "《考异》", in: app)
        assertReadingText("六月丙午", also: "七月壬午", in: app)
        shot("v305-huang-chao-accounts", app)
    }

    @MainActor func testV305SaltOfficeDoesNotImplyTransfer() {
        let app = openSearchEvent("田令孜兼两池榷盐使", id: "v305_salt_office")
        openEventGuide("v305_obj_salt", title: "河中两池盐利如何牵动神策军", in: app)
        assertReadingText("安邑、解县两池曾隶盐铁", also: "本地租税", in: app)
        assertReadingText("王重荣不走", also: "未成为实际交割", in: app)
        shot("v305-salt-office", app)
    }

    @MainActor func testV305GuangqiLunarYearKeepsSearchAndReadingAligned() {
        let app = openSearchEvent("僖宗再出长安，先赴凤翔", id: "v305_fengxiang_again")
        XCTAssertTrue(app.staticTexts["光启元年十二月25日（886）"].exists)
        shot("v305-fengxiang-dual-date", app)
        openEventGuide("v305_obj_sha", title: "两次沙苑交兵，对手为何不同", in: app)
        assertReadingText("光启元年河中两池争执后", also: "朱玫、李昌符", in: app)
        assertReadingText("前者在886年1月底", also: "后者在2月初", in: app)
        shot("v305-both-shayuan-battles", app)
    }

    @MainActor func testV305ResidentsReturnAfterRecapture() {
        let app = openSearchEvent("王徽兼知京兆，招抚流散居民", id: "v305_zhaohui_return")
        openEventGuide("v305_obj_capital", title: "长安收复后，居民何时能回来", in: app)
        assertReadingText("次年王徽兼知京兆", also: "户口稍归", in: app)
        assertReadingText("次年关东诸镇才上表请返", also: "885年春", in: app)
        shot("v305-changan-returnees", app)
    }

    @MainActor func testV304TangChapterOpensCarvedGuangmingDates() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-guangming-changan-and-chengdu"]
        reach(chapter, in: app)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v304_obj_cliff"]
        revealAboveTabBar(reading, in: app)
        shot("v304-tang-readings", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["广元千佛崖的广明、中和题记"].waitForExistence(timeout: 5))
        assertReadingText("田匡祚、赵师容、张齐嵩", also: "吕延宥", in: app)
        assertReadingText("七月唐廷改元", also: "公历已是882年1月", in: app)
        shot("v304-qianfoya-inscriptions", app)
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(reading.isHittable)
    }

    @MainActor func testV304CapitalFallPreservesLunarAndCivilYears() {
        let app = openSearchEvent("黄巢前锋柴存进入长安", id: "v304_vanguard")
        XCTAssertTrue(app.staticTexts["广明元年十二月5日（881）"].exists)
        openEventGuide("v304_obj_dates", title: "长安失守为什么会看到880和881", in: app)
        assertReadingText("广明元年正月在880年", also: "公历881年1月", in: app)
        assertReadingText("前锋柴存进入长安", also: "壬辰在含元殿称帝", in: app)
        shot("v304-capital-dual-dates", app)
    }

    @MainActor func testV304TongPassRationsLeadToZhangBiography() {
        let app = openSearchEvent("潼关关楼遭焚", id: "v304_guancheng")
        openEventGuide("v304_obj_pass", title: "潼关守军的粮饷和援兵到了吗", in: app)
        assertReadingText("华州州府已空", also: "部众带粮三日", in: app)
        assertReadingText("辛巳记黄巢据潼关", also: "壬午才写守军溃散", in: app)
        shot("v304-tong-pass-supplies", app)
        let person = app.buttons["explore_t_zhangchengfan"]
        revealAboveTabBar(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "张承范")
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["张承范出京守关时怎样请粮请援"].exists)
        shot("v304-zhang-chengfan-longread", app)
    }

    @MainActor func testV304FanCalendarKeepsProvenanceAndPrintUncertainty() {
        let app = openSearchEvent("成都樊赏家历记中和二年", id: "v304_fan_calendar")
        openEventGuide("v304_obj_fan", title: "中和二年成都樊赏家历", in: app)
        assertReadingText("Or.8210/P.10", also: "高26厘米、宽8厘米", in: app)
        assertReadingText("泥版的解释", also: "印版本体没有随纸留存", in: app)
        shot("v304-fan-calendar", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let collection = app.buttons["source_v304_fan"]
        revealAboveTabBar(collection, in: app)
        XCTAssertTrue(collection.label.contains("英国图书馆"))
        XCTAssertTrue(app.staticTexts["sourceKind_v304_fan"].label.contains("图像与档案"))
        shot("v304-fan-collection-source", app)
    }

    @MainActor func testV304CivilianLossesDistinguishBothOccupations() {
        let app = openSearchEvent("黄巢重入长安，坊市居民遭报复", id: "v304_reprise")
        openEventGuide("v304_obj_civilians", title: "长安坊市在反攻中经历了什么", in: app)
        assertReadingText("有人出迎、递箭", also: "冒用军号劫掠", in: app)
        assertReadingText("居民遭报复性屠杀", also: "完整的户籍统计", in: app)
        assertReadingText("入山筑栅", also: "长安米价暴涨", in: app)
        shot("v304-changan-civilians", app)
    }

    @MainActor func testV304ZhuSwitchSeparatesDefectionAndRenaming() {
        let app = openSearchEvent("朱温举同州降王重荣", id: "v304_wen_defects")
        openEventGuide("v304_obj_switch", title: "朱温从同州投向河中之后", in: app)
        assertReadingText("九月丙戌", also: "旧纪置八月", in: app)
        assertReadingText("十月另记授朱温", also: "赐名全忠", in: app)
        shot("v304-tongzhou-defection", app)
    }

    @MainActor func testV304ReliefDecreeDiffersFromAbandonedLoan() {
        let app = openSearchEvent("广明改元诏减遭兵地区旧赋四成", id: "v304_tax_order")
        openEventGuide("v304_obj_tax", title: "广明诏减税与向商人借财", in: app)
        assertReadingText("诸色税赋按十分减四", also: "地方簿书", in: app)
        assertReadingText("敕拟借其半", also: "命令遂止", in: app)
        shot("v304-guangming-tax-order", app)
    }

    @MainActor func testV303CalendarSeparatesUseYearAndPrintingPlace() {
        let app = openSearchEvent("敦煌印本历日留存乾符四年", id: "v303_calendar")
        XCTAssertTrue(app.staticTexts["乾符四年（历日所记）（877）"].exists)
        openEventGuide("v303_obj_calendar", title: "乾符四年丁酉岁印本历日", in: app)
        assertReadingText("Or.8210/P.6", also: "不能据藏经洞位置确定作坊", in: app)
        assertReadingText("835年", also: "成都樊赏家", in: app)
        shot("v303-qianfu-printed-calendar", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let catalog = app.buttons["source_v303_calendar_catalog"]
        revealAboveTabBar(catalog, in: app)
        XCTAssertTrue(app.staticTexts["sourceKind_v303_calendar_catalog"].label.contains("图像与档案"))
        shot("v303-calendar-collection-source", app)
    }

    @MainActor func testV303TangChapterOpensDaibeiGrainReading() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-qianfu-from-daibei-to-guangzhou"]
        reach(chapter, in: app)
        chapter.tap()
        let reading = app.buttons["dynastyReading_v303_obj_daibei"]
        revealAboveTabBar(reading, in: app)
        shot("v303-tang-readings", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["代北军粮从何处断供"].waitForExistence(timeout: 5))
        assertReadingText("代北连年饥荒", also: "缩减士卒衣米", in: app)
        assertReadingText("斗鸡台", also: "朝廷未准", in: app)
        assertReadingText("借商人钱助军", also: "旧纪", in: app)
        shot("v303-daibei-grain", app)
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(reading.isHittable)
    }

    @MainActor func testV303GuangzhouGlassUsesMuseumEvidence() {
        let app = openSearchEvent("于琮以广州市舶宝货为由", id: "v303_port_offices")
        openEventGuide("v303_obj_glass", title: "广州宫署遗址出土唐代玻璃碗", in: app)
        assertReadingText("南越国宫署遗址", also: "口径7.7厘米", in: app)
        assertReadingText("伊斯兰玻璃", also: "化学成分", in: app)
        assertReadingText("不能将它定到879年围城", also: "不能用碗估计", in: app)
        shot("v303-guangzhou-glass", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let collection = app.buttons["source_v303_glass"]
        revealAboveTabBar(collection, in: app)
        XCTAssertTrue(collection.label.contains("南越王博物院"))
        XCTAssertTrue(app.staticTexts["sourceKind_v303_glass"].label.contains("文博机构"))
        shot("v303-glass-museum-source", app)
    }

    @MainActor func testV303ForeignMerchantsFiguresStayAttributed() {
        let app = openSearchEvent("广州城中外来商人受到攻城冲击", id: "v303_guangzhou_people")
        openEventGuide("v303_obj_merchants", title: "广州破城如何见于海商世界的记述", in: app)
        assertReadingText("阿布·宰德·西拉菲", also: "现无可验的同时期名单", in: app)
        assertReadingText("数字很可能夸大", also: "航路调整", in: app)
        shot("v303-guangzhou-merchant-evidence", app)
    }

    @MainActor func testV303ShangJunchangConflictingReportsLeadToYangArticle() {
        let app = openSearchEvent("尚君长案奉诏勘问未明", id: "v303_shang_conflicting")
        openEventGuide("v303_obj_hearing", title: "尚君长为何同时见于降书和捷报", in: app)
        assertReadingText("颍州西南作战生擒", also: "宋威遣兵在途中截取", in: app)
        assertReadingText("归仁绍", also: "未能查明", in: app)
        shot("v303-shang-surrender-and-hearing", app)
        let person = app.buttons["explore_t_yangfuguang"]
        revealAboveTabBar(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["personName"].label, "杨复光")
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["杨复光怎样在行营招降与朝廷调查之间行事"].exists)
        shot("v303-yang-fuguang-longread", app)
    }

    @MainActor func testV303WangXianzhiDeathKeepsBattleVariants() {
        let app = openSearchEvent("编年载曾元裕在黄梅破王仙芝", id: "v303_huangmei")
        openEventGuide("v303_obj_huangmei", title: "从申州东到黄梅，王仙芝余部往哪里去", in: app)
        assertReadingText("申州东大破王仙芝", also: "罢病中的宋威", in: app)
        assertReadingText("黄梅胜捷并传首", also: "宋威援洪州", in: app)
        shot("v303-huangmei-battle-variants", app)
    }

    @MainActor func testV303NanzhaoGarrisonReductionPrecedesProtocolTalks() {
        let app = openSearchEvent("唐廷准辛谠所请", id: "v303_yong_relief")
        openEventGuide("v303_obj_southwest", title: "邕州撤戍之后，南诏和唐廷争议什么", in: app)
        assertReadingText("饷费沉重", also: "仍留部分军队", in: app)
        assertReadingText("徐云虔抵善阐", also: "仍未奉表称贡", in: app)
        shot("v303-yongzhou-and-shanchen", app)
    }

    @MainActor func testV303JingmenKeepsTwoPursuitsSeparate() {
        let app = openSearchEvent("刘巨容、曹全晸败黄巢于荆门", id: "v303_jingmen")
        openEventGuide("v303_obj_north", title: "由桂州北上之后，荆门战果为何未能扩大", in: app)
        assertReadingText("刘汉宏在黄巢军抵达前", also: "大雪", in: app)
        assertReadingText("刘氏因担心事毕受冷待", also: "曹氏追过江后", in: app)
        shot("v303-jingmen-pursuits", app)
    }

    @MainActor func testV302TangChapterOpensChengduArchaeology() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-qianfu-relief-and-mobilization"]
        XCTAssertTrue(chapter.waitForExistence(timeout: 5))
        chapter.tap()
        let reading = app.buttons["dynastyReading_v302_obj_luocheng"]
        revealAboveTabBar(reading, in: app)
        shot("v302-tang-readings", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["成都罗城城垣遗址"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["建筑与纪念"].exists)
        assertReadingText("从八月至十一月筑罗城", also: "役者十日以内轮换", in: app)
        assertReadingText("墙体内外包砖", also: "砖石散水", in: app)
        assertReadingText("通锦路唐净众寺园林遗址", also: "城墙外", in: app)
        shot("v302-luocheng-archaeology", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let fieldStudy = app.buttons["source_v302_wall"]
        revealAboveTabBar(fieldStudy, in: app)
        XCTAssertTrue(fieldStudy.label.contains("中国国家博物馆"))
        shot("v302-luocheng-sources", app)
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(reading.isHittable)
    }

    @MainActor func testV302GrainReliefDistinguishesApprovalAndImplementation() {
        let app = openSearchEvent("卢携请停催旧欠", id: "v302_granary_order")
        XCTAssertTrue(app.staticTexts["乾符元年正月（874）"].exists)
        openEventGuide("v302_obj_famine", title: "从蓬实和槐叶读关东灾荒", in: app)
        assertReadingText("贫家磨蓬实充面", also: "贮槐叶作菜", in: app)
        assertReadingText("朝廷允准", also: "有司不能执行", in: app)
        shot("v302-famine-evidence", app)
        let person = app.buttons["explore_t_luxie_tang"]
        revealAboveTabBar(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["卢携的关东赈荒奏怎样进入朝议"].exists)
        shot("v302-luxie-longread", app)
    }

    @MainActor func testV302ChangyuanDatesDoNotMergeGatheringAndCapture() {
        let app = openSearchEvent("编年把王仙芝在长垣聚兵", id: "v302_changyuan_first")
        XCTAssertTrue(app.staticTexts["乾符元年年末（编年）（874）"].exists)
        openEventGuide("v302_obj_changyuan", title: "王仙芝何时起于长垣，黄巢何时响应", in: app)
        assertReadingText("乾符元年年末（874）", also: "乾符二年五月（875）", in: app)
        assertReadingText("冤句人黄巢起众响应", also: "同一部军长", in: app)
        shot("v302-changyuan-chronology", app)
    }

    @MainActor func testV302IssueOfReinforcementsDistinguishesRequestAndOrder() {
        let app = openSearchEvent("西川请省三路援军", id: "v302_shorten_reinforcement")
        openEventGuide("v302_obj_crossing", title: "从扼守大渡河到成都开门复业", in: app)
        assertReadingText("翌年正月列节度使任命", also: "开门", in: app)
        assertReadingText("只明确停止河东兵", also: "长武军到蜀后才返", in: app)
        shot("v302-chengdu-reopens", app)
    }

    @MainActor func testV302GarrisonSeparatesStipendsAndLaterDiscipline() {
        let app = openSearchEvent("编年载成都突将及家属", id: "v302_guard_purge")
        XCTAssertTrue(app.staticTexts["乾符二年六月（875）"].exists)
        openEventGuide("v302_obj_soldiers", title: "成都突将的职名和衣粮为何引发争执", in: app)
        assertReadingText("870年成都被围", also: "缴回职牒", in: app)
        assertReadingText("王殷劝止株连", also: "名单逐项复核", in: app)
        shot("v302-chengdu-garrison", app)
    }

    @MainActor func testV302YizhouVictoryAndCorrectionBothAppear() {
        let app = openSearchEvent("宋威奏沂州捷", id: "v302_false_victory")
        XCTAssertTrue(app.staticTexts["乾符三年七月（876）"].exists)
        openEventGuide("v302_obj_yi", title: "沂州奏捷为何导致二次征兵", in: app)
        assertReadingText("在上年末任命后", also: "乾符三年七月", in: app)
        assertReadingText("宋威报其已死", also: "只得再征", in: app)
        shot("v302-yizhou-report", app)
    }

    @MainActor func testV302QizhouOfferIsNotAnAcceptedCommission() {
        let app = openSearchEvent("汝州王镣联络裴渥", id: "v302_xia_qi")
        openEventGuide("v302_obj_qi", title: "蕲州议授官后，两军为何分道", in: app)
        assertReadingText("所执王镣联络", also: "王铎则在朝", in: app)
        assertReadingText("左神策军押牙兼监察御史", also: "本人受命", in: app)
        assertReadingText("王仙芝当时未受命", also: "尚君长仍随仙芝", in: app)
        shot("v302-qizhou-negotiation", app)
    }

    @MainActor func testV302WangYingFollowsWaterRouteAndNegotiation() {
        let app = openSearchEvent("狼山镇将王郢因赏给争议", id: "v302_wangying_start")
        openEventGuide("v302_obj_runzhou", title: "王郢如何从狼山兵变走向江海", in: app)
        assertReadingText("王郢等六十九人", also: "876年二月", in: app)
        assertReadingText("乘船泛江入海", also: "福建", in: app)
        assertReadingText("王郢拥兵迁延", also: "望海镇使", in: app)
        shot("v302-wangying-shipping", app)
    }

    @MainActor func testV301TangChapterOpensFamenAndKeepsPlace() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-xiantong-relic-transition"]
        XCTAssertTrue(chapter.waitForExistence(timeout: 5))
        chapter.tap()
        let link = app.buttons["dynastyReading_v60_obj_famen"]
        revealAboveTabBar(link, in: app)
        shot("v301-tang-readings", app)
        link.tap()
        XCTAssertTrue(app.staticTexts["法门寺唐代地宫"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["建筑与纪念"].exists)
        assertReadingText("旧纪记懿宗将寺中", also: "1987年", in: app)
        assertReadingText("同在地宫的物品", also: "僖宗供奉", in: app)
        shot("v301-famen-archaeology", app)
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(link.isHittable)
    }

    @MainActor func testV301ChengduReadsResidentsDefendersAndRelief() {
        let app = openSearchEvent("西川百姓入成都避兵", id: "v301_chengdu_refuge")
        openEventGuide("v301_obj_rong", title: "成都守城时怎样安置入城民众", in: app)
        assertReadingText("以筐盎遮雨", also: "摩诃池水", in: app)
        assertReadingText("参谋，和前泸州刺史杨庆复", also: "城外统援军的是颜庆复", in: app)
        assertReadingText("把毗桥胜报与西川解围", also: "新都战事", in: app)
        shot("v301-chengdu-residents", app)
    }

    @MainActor func testV301SizhouPreservesBothDocuments() {
        let app = openSearchEvent("泗州改为团练", id: "v301_sizhou_split")
        XCTAssertTrue(app.staticTexts["咸通十一年六月（870）"].exists)
        openEventGuide("v301_obj_xusi", title: "战后为何把泗州划给淮南", in: app)
        assertReadingText("降作支郡则粮饷不足", also: "泗州改设团练", in: app)
        assertReadingText("同年十一月再以徐州", also: "徐、宿、濠、泗四州", in: app)
        shot("v301-xusi-orders", app)
    }

    @MainActor func testV301DingbianReorganizationAndActingOfficeAreSeparate() {
        let app = openSearchEvent("裁撤定边军，七州归西川", id: "v301_dingbian_return")
        openEventGuide("v301_obj_dingbian_end", title: "定边军裁撤后七州归何处", in: app)
        assertReadingText("废定边军", also: "以七州归西川", in: app)
        assertReadingText("五月先任留后", also: "十月才正式接领", in: app)
        shot("v301-dingbian-reorganization", app)
    }

    @MainActor func testV301PrincessCaseConnectsEvidenceAndMother() {
        let app = openSearchEvent("同昌公主病亡", id: "v301_tong_died")
        openEventGuide("v301_obj_tong_death", title: "同昌公主案如何扩大到医官亲属", in: app)
        assertReadingText("公主传记咸通十年薨", also: "咸通十一年八月", in: app)
        assertReadingText("韩宗绍", also: "韩绍宗", in: app)
        shot("v301-princess-case", app)
        let princess = app.buttons["explore_t_tongchang_gongzhu"]
        revealAboveTabBar(princess, in: app)
        princess.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        let relationships = app.buttons["category_relationships"]
        reach(relationships, in: app)
        relationships.tap()
        let mother = app.buttons["parent_t_guo_shufei_tang"]
        revealAboveTabBar(mother, in: app)
        XCTAssertTrue(mother.label.contains("郭淑妃"))
        shot("v301-princess-family", app)
        mother.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["郭淑妃与同昌公主的母女记载"].exists)
        shot("v301-guo-longread", app)
    }

    @MainActor func testV301AccessionDistinguishesOrdersAndDates() {
        let app = openSearchEvent("懿宗去世，僖宗于柩前即位", id: "v301_enthronement")
        openEventGuide("v301_obj_succession", title: "懿宗至僖宗的立储和即位怎样记", in: app)
        assertReadingText("懿宗第五子初名儼", also: "刘行深、韩文约", in: app)
        assertReadingText("同一辛巳日", also: "二十日才柩前即位", in: app)
        assertReadingText("九月编年载上谥惠安", also: "先于懿宗去世", in: app)
        shot("v301-succession-dates", app)
    }

    @MainActor func testV301RoyalTeaBelongsToSuccessorOffering() {
        let app = openSearchEvent("僖宗下诏送还法门寺佛骨", id: "v301_relic_return")
        openEventGuide("v301_obj_tea", title: "法门寺地宫皇家供佛茶具", in: app)
        XCTAssertTrue(app.staticTexts["器物"].exists)
        assertReadingText("七件套皇家供佛茶具", also: "所有饮茶用具", in: app)
        assertReadingText("宫廷造办机构文思院", also: "僖宗供奉", in: app)
        assertReadingText("懿宗在873年", also: "874年", in: app)
        shot("v301-famen-tea", app)
    }

    @MainActor func testV301JianlingShowsBurialAndLocalSource() {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("唐懿宗简陵")
        let tomb = app.buttons["search_tomb_v301_jianling_tomb"]
        guard tomb.waitForExistence(timeout: 6) else { return XCTFail("唐懿宗简陵未显示在搜索结果中") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["陵寝与历史"].waitForExistence(timeout: 5))
        assertReadingText("懿宗于873年七月", also: "紫金山", in: app)
        shot("v301-jianling", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let gazetteer = app.buttons["source_v301_jianling"]
        revealAboveTabBar(gazetteer, in: app)
        XCTAssertTrue(gazetteer.label.contains("富平县志"))
        shot("v301-jianling-source", app)
    }

    @MainActor func testV300TangChapterOpensDatedPrint() {
        let app = launch(enterFamily: false)
        let tang = app.buttons["dynasty_tang"]
        reach(tang, in: app, attempts: 12)
        tang.tap()
        let interpretation = app.buttons["dynastyInterpretation_tang"]
        reach(interpretation, in: app, attempts: 14)
        interpretation.tap()
        let contents = app.buttons["dynastyContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        let chapter = app.buttons["dynastyChapter_tang-xiantong-soldiers-print"]
        XCTAssertTrue(chapter.waitForExistence(timeout: 5))
        chapter.tap()
        XCTAssertTrue(app.staticTexts["桂州归兵、泗州粮船与敦煌印卷"].isHittable)
        let reading = app.buttons["dynastyReading_v60_obj_diamond"]
        revealAboveTabBar(reading, in: app)
        shot("v300-tang-readings", app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["咸通九年雕版《金刚经》"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["典籍文书"].exists)
        assertReadingText("馆藏目录列此本长499.5厘米", also: "七张印纸", in: app)
        assertReadingText("题记署咸通九年四月十五日", also: "王玠为二亲", in: app)
        assertReadingText("莫高窟藏经洞发现", also: "最初雕印地点", in: app)
        shot("v300-diamond-scroll", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let archive = app.buttons["source_v300_diamond"]
        revealAboveTabBar(archive, in: app)
        XCTAssertTrue(archive.label.contains("Or.8210/P.2"))
        shot("v300-diamond-source", app)
        app.navigationBars.buttons.firstMatch.tap()
        XCTAssertTrue(reading.isHittable)
    }

    @MainActor func testV300GarrisonDurationAndCountsStayDistinct() {
        let app = openSearchEvent("徐泗不更换久戍桂州", id: "v300_garrison_delay")
        openEventGuide("v300_obj_supply", title: "三年一代为何拖到六年", in: app)
        assertReadingText("赴邕管戍守拟募三千", also: "分八百别戍桂州", in: app)
        assertReadingText("最初约三年一代", also: "把旧戍再留一年", in: app)
        assertReadingText("起事的徐州戍卒五百", also: "沿途扩充", in: app)
        shot("v300-garrison-duration", app)
    }

    @MainActor func testV300SizhouGrainAndXinBiography() {
        let app = openSearchEvent("辛谠接引盐米船", id: "v300_xin_provisions")
        openEventGuide("v300_obj_river", title: "泗州的盐米怎样送进城", in: app)
        assertReadingText("米舟三艘、盐舟一艘", also: "米舟九艘", in: app)
        assertReadingText("旧纪把解围写在八月", also: "四月战事段", in: app)
        shot("v300-sizhou-grain", app)
        let xin = app.buttons["explore_t_xindang"]
        revealAboveTabBar(xin, in: app)
        xin.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["辛谠如何为孤城筹援"].waitForExistence(timeout: 5))
        shot("v300-xin-longread", app)
    }

    @MainActor func testV300TaxReliefSeparatesLocalResidentsAndTroops() {
        let app = openSearchEvent("徐、宿、濠、泗获免三年税役", id: "v300_exemption")
        XCTAssertTrue(app.staticTexts["咸通十年十月（869）"].exists)
        openEventGuide("v300_obj_aftermath", title: "战后怎样归田、减税和恤伤", in: app)
        assertReadingText("夏秋两税和各色差役", also: "另行勘验", in: app)
        assertReadingText("允许归来的旧主辨认田宅", also: "原有仓窖也应归还", in: app)
        assertReadingText("可以不继续领军粮", also: "永久伤残者", in: app)
        shot("v300-after-war", app)
    }

    @MainActor func testV300SeaReportAndEngravingDatesAreSeparate() {
        let app = openSearchEvent("高骈奏报清理安南", id: "v300_sea_report")
        XCTAssertTrue(app.staticTexts["咸通八年三月（867）"].exists)
        openEventGuide("v300_obj_sea", title: "天威遥碑怎样记开海路", in: app)
        assertReadingText("咸通九年", also: "咸通十一年刻立的可能", in: app)
        assertReadingText("雷电神助", also: "施工手段的直接证据", in: app)
        shot("v300-sea-inscription", app)
    }

    @MainActor func testV300PrincessMarriageAndLaterOfficeAreSeparate() {
        let app = openSearchEvent("同昌公主下嫁韦保衡", id: "v300_tong_marriage")
        XCTAssertTrue(app.staticTexts["咸通十年正月（869）"].exists)
        openEventGuide("v300_obj_court", title: "同昌公主赐第与驸马入翰林", in: app)
        assertReadingText("懿宗和郭淑妃之女", also: "广化里", in: app)
        assertReadingText("三月充翰林学士", also: "咸通十一年四月", in: app)
        shot("v300-tongchang-marriage", app)
    }

    @MainActor func testV300TreasuryReadsPaymentTermsAndAccounts() {
        let app = openSearchEvent("曹确请把备边钱绢", id: "v300_treasury_route")
        XCTAssertTrue(app.staticTexts["咸通八年九月（867）"].exists)
        openEventGuide("v300_obj_treasury", title: "备边钱绢为何改道进京", in: app)
        assertReadingText("三月和九月两限", also: "除陌钱抵补旧欠", in: app)
        assertReadingText("别编一纲", also: "入库与账目却分开", in: app)
        let cao = app.buttons["explore_t_caoque"]
        revealAboveTabBar(cao, in: app)
        cao.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 5))
        openArticle(in: app)
        let contents = app.buttons["articleContents"]
        XCTAssertTrue(contents.waitForExistence(timeout: 5))
        contents.tap()
        app.buttons["一年的钱绢分几时入库"].tap()
        assertReadingText("大中八年至咸通四年", also: "六至八年重新积欠", in: app)
        shot("v300-treasury-accounts", app)
    }

    @MainActor func testV299PrinceAccountShowsBothRoyalTitles() {
        let app = openSearchEvent("李侃封郢王", id: "v299_two_princes")
        XCTAssertTrue(app.staticTexts["咸通六年七月（865）"].exists)
        let prince = app.buttons["explore_t_likan_wei"]
        revealAboveTabBar(prince, in: app)
        prince.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 5))
        XCTAssertEqual(name.label, "李侃")
        openArticle(in: app)
        assertReadingText("把李侃受封郢王和李儼受封普王同列", also: "僖宗原名儼", in: app)
        shot("v299-ying-and-pu-titles", app)
    }

    @MainActor func testV299JiaozhiSeparatesSiegeCaptureAndJinghai() {
        let app = openSearchEvent("新纪载高骈克安南", id: "v299_retake")
        XCTAssertTrue(app.staticTexts["咸通七年十月（866）"].exists)
        openEventGuide("v299_obj_reports", title: "交趾捷报为何影响主帅更换", in: app)
        assertReadingText("旧纪把收复安南写在咸通六年秋", also: "十一月置静海军", in: app)
        assertReadingText("得到的是高骈停留峰州的报告", also: "王晏权接替", in: app)
        shot("v299-jiaozhi-dates-and-reports", app)
    }

    @MainActor func testV299RecruitmentPreservesSupplyAndReliefTerms() {
        let app = openSearchEvent("徐泗募兵分批赴邕管戍守", id: "v299_xu_recruit")
        XCTAssertTrue(app.staticTexts["咸通五年五月（864）"].exists)
        openEventGuide("v299_obj_relief", title: "战时馆驿、商船和戍兵如何分担", in: app)
        assertReadingText("潭、桂各赐三万贯", also: "馆驿息利本钱", in: app)
        assertReadingText("每满五百", also: "替换", in: app)
        shot("v299-mobilization-relief", app)
    }

    @MainActor func testV299ShouanOpensSuccessionEvidenceAndBiography() {
        let app = openSearchEvent("寿安公主为成德接任上表", id: "v299_shouan_petition")
        XCTAssertTrue(app.staticTexts["咸通七年四月（866）"].exists)
        openEventGuide("v299_obj_chengde", title: "寿安公主怎样为成德接任上表", in: app)
        assertReadingText("编年六月写王景崇为留后", also: "十二月正式授为节度使", in: app)
        shot("v299-chengde-transfer", app)
        let princess = app.buttons["explore_t_shouan_gongzhu"]
        reach(princess, in: app)
        princess.tap()
        XCTAssertEqual(app.staticTexts["personName"].label, "寿安公主")
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let answerChapter = app.buttons["上表得到怎样的答复"]
        XCTAssertTrue(answerChapter.waitForExistence(timeout: 5))
        answerChapter.tap()
        assertReadingText("相关恩命还待处置", also: "待祔庙礼成", in: app)
        shot("v299-shouan-biography", app)
    }

    @MainActor func testV299WeiBoEpitaphKeepsDeathAndHandoffSeparate() {
        let app = openSearchEvent("魏博军中推何全皞", id: "v299_he_handoff")
        openEventGuide("v299_obj_he_stele", title: "何弘敬墓志留下哪些魏博线索", in: app)
        assertReadingText("万堤农场", also: "青石志盖", in: app)
        assertReadingText("编年六月", also: "系于三月", in: app)
        shot("v299-weibo-epitaph", app)
    }

    @MainActor func testV299MourningSeparatesGardenAndTemple() {
        let app = openSearchEvent("孝明郑皇后葬于景陵旁园", id: "v299_dowager_burial")
        XCTAssertTrue(app.staticTexts["咸通七年五月（866）"].exists)
        openEventGuide("v299_obj_mourning", title: "两位皇后的庙礼与景陵旁园", in: app)
        assertReadingText("咸通六年正月载懿安郭皇后始配享", also: "王皞", in: app)
        assertReadingText("七年五月葬于景陵侧", also: "神主入别庙", in: app)
        shot("v299-jingling-and-ancestral-rites", app)
    }

    @MainActor func testV299HongzhouReadingConnectsRegionalGrainAndTroops() {
        let app = openSearchEvent("洪州置镇南军", id: "v299_hongzhou_army")
        XCTAssertTrue(app.staticTexts["咸通六年五月（865）"].exists)
        openEventGuide("v299_obj_hongzhou", title: "江西镇南军能怎样接济岭南", in: app)
        assertReadingText("以洪州为节点", also: "严譔", in: app)
        assertReadingText("运米至广州", also: "训练和存粮", in: app)
        shot("v299-hongzhou-supplies", app)
    }

    @MainActor func testV298LiangzhouKeepsAllThreeDates() {
        let app = openSearchEvent("敦煌奏文回记张议潮克凉州", id: "v298_liang_action")
        XCTAssertTrue(app.staticTexts["咸通二年（861）"].exists)
        openEventGuide("v298_obj_liang", title: "凉州何时克复，奏报为何跨年", in: app)
        assertReadingText("敦煌写本S.6342", also: "咸通二年收凉州", in: app)
        assertReadingText("《新唐书》记咸通三年三月", also: "《资治通鉴》记咸通四年三月", in: app)
        shot("v298-liangzhou-dates", app)
    }

    @MainActor func testV298HaimenSeparatesOfficeFromRecovery() {
        let app = openSearchEvent("海门镇暂设行交州", id: "v298_haimen_setup")
        XCTAssertTrue(app.staticTexts["咸通四年六月（863）"].exists)
        openEventGuide("v298_obj_jiaozhi", title: "交趾城陷之后，安南都护府迁到哪里", in: app)
        assertReadingText("咸通四年正月", also: "二月初七", in: app)
        assertReadingText("七月在行交州再置安南都护府", also: "地点仍是海门", in: app)
        shot("v298-haimen-offices", app)
    }

    @MainActor func testV298ShippingShowsMerchantsAndBoatWorkers() {
        let app = openSearchEvent("运粮官借和雇之名扣留商船", id: "v298_merchant_ships")
        openEventGuide("v298_obj_routes", title: "从湘江到海路，战时粮食怎样运", in: app)
        assertReadingText("江西和湖南的运粮队要溯湘江", also: "澪渠及漓水", in: app)
        assertReadingText("请造千斛大舟", also: "沿海运到广州", in: app)
        assertReadingText("以和雇之名征取商舟", also: "限制额外扣船", in: app)
        shot("v298-shipping-workers", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let decree = app.buttons["source_v298_later_decree"]
        reach(decree, in: app)
        XCTAssertTrue(decree.isHittable)
        shot("v298-shipping-sources", app)
    }

    @MainActor func testV298ReliefKeepsTaxAndCommerceSeparate() {
        let app = openSearchEvent("唐廷减安南受害户税", id: "v51t_annam_relief")
        XCTAssertTrue(app.staticTexts["咸通四年七月（863）"].exists)
        openEventGuide("v298_obj_trade", title: "从溪洞到珠池，战时诏书关心哪些生计", in: app)
        assertReadingText("宋戎、李良瑍", also: "量事救恤", in: app)
        assertReadingText("两税、丁钱暂免两年", also: "茶药", in: app)
        shot("v298-relief-and-trade", app)
    }

    @MainActor func testV298FanchuoConnectsBookWithAuthor() {
        let app = openSearchEvent("樊绰撰《蛮书》", id: "v298_fanchuo_book")
        let person = app.buttons["explore_t_fanchuo_tang"]
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "樊绰")
        openArticle(in: app)
        assertReadingText("《宋史》艺文志著录樊绰《云南志》", also: "向达、木芹", in: app)
        shot("v298-fanchuo-reader", app)
    }

    @MainActor func testV298PrincesOpenSourcedParent() {
        let app = openSearchEvent("李佾、李侹、李佶分封", id: "v298_three_princes")
        XCTAssertTrue(app.staticTexts["咸通三年十月（862）"].exists)
        openEventGuide("v298_obj_princes", title: "魏、凉、蜀三王为何见于同一日", in: app)
        assertReadingText("李佾封魏、李侹封凉、李佶封蜀", also: "同日受封", in: app)
        let prince = app.buttons["explore_t_liting_liang"]
        reach(prince, in: app)
        prince.tap()
        XCTAssertEqual(app.staticTexts["personName"].label, "李侹")
        reach(app.buttons["category_relationships"], in: app)
        app.buttons["category_relationships"].tap()
        let father = app.buttons["parent_t_yizong"]
        reach(father, in: app)
        XCTAssertTrue(father.label.contains("父亲"))
        shot("v298-liang-prince-parent", app)
        father.tap()
        XCTAssertEqual(app.staticTexts["personName"].label, "李漼")
        reach(app.buttons["category_relationships"], in: app)
        app.buttons["category_relationships"].tap()
        let children = app.buttons["allChildren"]
        reach(children, in: app)
        children.tap()
        let wei = app.buttons["member_t_liyi_wei"]
        let liang = app.buttons["member_t_liting_liang"]
        let shu = app.buttons["member_t_liji_shu"]
        XCTAssertTrue(wei.waitForExistence(timeout: 5))
        for prince in [wei, liang, shu] {
            reach(prince, in: app)
            XCTAssertTrue(prince.isHittable)
        }
        XCTAssertTrue(wei.label.contains("长子"))
        XCTAssertTrue(liang.label.contains("第2子"))
        XCTAssertTrue(shu.label.contains("第3子"))
        XCTAssertLessThan(wei.frame.minY, liang.frame.minY)
        XCTAssertLessThan(liang.frame.minY, shu.frame.minY)
        shot("v298-yizong-children", app)
    }

    @MainActor func testV298XuzhouSeparatesOfficerAndMilitaryReorganization() {
        let app = openSearchEvent("徐州武宁军逐节度使温璋", id: "v298_wen_expelled")
        XCTAssertTrue(app.staticTexts["咸通三年七月（862）"].exists)
        openEventGuide("v298_obj_xuzhou", title: "武宁军为何在862年被拆分", in: app)
        assertReadingText("温璋被军人驱逐", also: "咸通三年七月", in: app)
        assertReadingText("忠武、义成兵随王式赴徐州", also: "各地", in: app)
        shot("v298-xuzhou-reorganization", app)
    }

    @MainActor func testV297RegencyAndAccessionStaySeparate() {
        let app = openSearchEvent("郓王李温立为皇太子监国", id: "v297_regent")
        XCTAssertTrue(app.staticTexts["大中十三年八月7日（859）"].exists)
        openEventGuide("v297_obj_succession", title: "李温怎样从郓王走到柩前即位", in: app)
        assertReadingText("八月初七", also: "十三日", in: app)
        shot("v297-regency-and-accession", app)
        assertReadingText("说王宗实等矫诏立郓王", also: "指责王归长等矫诏", in: app)
        shot("v297-succession-accounts", app)
    }

    @MainActor func testV297ReignTitleFollowsTheNovemberDecree() {
        let app = openSearchEvent("懿宗郊祀后大赦", id: "v297_era_decree")
        XCTAssertTrue(app.staticTexts["咸通元年十一月（860）"].exists)
        openEventGuide("v297_obj_reign_title", title: "懿宗即位以后，为何还有大中纪年", in: app)
        assertReadingText("大中十四年二月", also: "咸通元年", in: app)
        assertReadingText("十一月郊庙礼毕御丹凤门", also: "随后大赦、改元", in: app)
        shot("v297-reign-name-dates", app)
    }

    @MainActor func testV297ZhenlingShowsBurialAndSite() {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("唐宣宗贞陵")
        let tomb = app.buttons["search_tomb_v61_tomb_zhenling"]
        guard tomb.waitForExistence(timeout: 10) else { return XCTFail("唐宣宗贞陵未显示在搜索结果中") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["陵寝与历史"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["陕西泾阳仲山南麓，崔黄村一带"].exists)
        assertReadingText("因山为陵", also: "线刻蔓草", in: app)
        shot("v297-zhenling-archaeology", app)
        let disclosure = app.buttons["资料与出处"]
        reach(disclosure, in: app)
        disclosure.tap()
        let source = app.buttons["source_v297_tomb"]
        reach(source, in: app)
        XCTAssertTrue(app.staticTexts["sourceKind_v297_tomb"].label.contains("dfz.shaanxi.gov.cn"))
        shot("v297-zhenling-sources", app)
    }

    @MainActor func testV297PrinceReadingConnectsAccessionWithLaterDeath() {
        let app = openSearchEvent("宗室传载夔王李滋去世", id: "v297_prince_dies")
        XCTAssertTrue(app.staticTexts["咸通四年（863）"].exists)
        let person = app.buttons["explore_t_lizi_kui"]
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李滋")
        openArticle(in: app)
        let chapter = app.staticTexts["会昌六年获封夔王"]
        reach(chapter, in: app)
        XCTAssertTrue(chapter.exists)
        shot("v297-prince-reader", app)
    }

    @MainActor func testV297EmpressReadingShowsBothChildren() {
        let app = openSearchEvent("郑太后尊为太皇太后", id: "v297_two_empresses")
        let person = app.buttons["explore_t_chao_yuanzhao"]
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "晁氏")
        openArticle(in: app)
        assertReadingText("晁氏生郓王李温和万寿公主", also: "翰林学士萧寘撰铭", in: app)
        shot("v297-chao-family-reading", app)
    }

    @MainActor func testV297TreasuryGuideDistinguishesSavingsFromLevies() {
        let app = openSearchEvent("张潜请奖节支的羡余", id: "v297_surplus_plea")
        XCTAssertTrue(app.staticTexts["大中十二年七月（858）"].exists)
        openEventGuide("v297_obj_treasury", title: "藩镇库有余钱，朝廷为什么仍要问来路", in: app)
        assertReadingText("不加赋、不减军粮", also: "省浮费", in: app)
        shot("v297-surplus-accounts", app)
    }

    @MainActor func testV297DunhuangLectureShowsDatedStudentNotes() {
        let app = openSearchEvent("智惠山在经卷记下随学听讲", id: "v297_listen_lecture")
        openEventGuide("v297_obj_workshops", title: "法成讲席留下经文、分门记和手记", in: app)
        assertReadingText("OA 102-MS-12", also: "三月十五日智惠山随学听", in: app)
        assertReadingText("分门记着重分科", also: "手记多是随讲解释", in: app)
        shot("v297-dunhuang-lecture-text", app)
        let disclosure = app.buttons["资料与出处"]
        reach(disclosure, in: app)
        disclosure.tap()
        let source = app.buttons["source_v297_idp"]
        reach(source, in: app)
        XCTAssertEqual(app.staticTexts["sourceKind_v297_idp"].label, "图像与档案　idp.bl.uk")
        shot("v297-dunhuang-lecture-source", app)
    }

    @MainActor func testV297ZhedongKeepsCaptureAndCapitalJudgmentSeparate() {
        let app = openSearchEvent("裘甫在剡县一带被擒", id: "v297_qiu_captured")
        XCTAssertTrue(app.staticTexts["咸通元年六月（860）"].exists)
        openEventGuide("v297_obj_zhedong", title: "裘甫起事之后，浙东怎样换帅与安民", in: app)
        assertReadingText("六月被擒", also: "八月至长安", in: app)
        shot("v297-zhedong-phases", app)
    }

    @MainActor func testV297CountyReliefExplainsLocalDecision() {
        let app = openSearchEvent("王式到越州交政", id: "v297_open_granaries")
        XCTAssertTrue(app.staticTexts["咸通元年四月（860）"].exists)
        openEventGuide("v297_obj_relief", title: "战时县仓怎样同时关系到军粮和民食", in: app)
        assertReadingText("王式到任却令诸县开仓赈贫", also: "主事者自己的理由", in: app)
        shot("v297-zhedong-granary", app)
    }

    @MainActor func testV296LaborRegisterExplainsHouseholdRankAndReview() {
        let app = openSearchEvent("县造差科簿", id: "v296_labor_register")
        XCTAssertTrue(app.staticTexts["大中九年闰四月（855）"].exists)
        shot("v296-labor-event", app)
        openEventGuide("v296_obj_labor", title: "差役轮到谁，县令凭什么派", in: app)
        assertReadingText("州刺史检验签署", also: "依据簿中次第轮派", in: app)
        shot("v296-rotation-register", app)
    }

    @MainActor func testV296ExaminationsDistinguishForgeryAndLeak() {
        let app = openSearchEvent("礼部贡院查明经伪帖案", id: "v296_forged_exam")
        XCTAssertTrue(app.staticTexts["大中九年正月至三月（855）"].exists)
        openEventGuide("v296_obj_exams", title: "贡院如何查漏题、伪帖与冒龄", in: app)
        assertReadingText("已经列名的十人一并落下", also: "考官责任", in: app)
        assertReadingText("查获的伪造堂印、堂帖案", also: "钱尚未交付", in: app)
        shot("v296-exam-cases", app)
    }

    @MainActor func testV296GeographyLinksToTheDunhuangCatalogue() {
        let app = openSearchEvent("韦澳为宣宗整理地方地理", id: "v296_local_atlas")
        openEventGuide("v296_obj_atlas", title: "敦煌残卷里怎样写一方山河", in: app)
        assertReadingText("伯希和敦煌写本P.2511", also: "河东道", in: app)
        shot("v296-geography-manuscript", app)
        let disclosure = app.buttons["资料与出处"]
        reach(disclosure, in: app)
        disclosure.tap()
        let catalogue = app.buttons["source_v296_p2511"]
        reach(catalogue, in: app)
        XCTAssertEqual(app.staticTexts["sourceKind_v296_p2511"].label, "图像与档案　idp.bl.uk")
        XCTAssertEqual(app.staticTexts["sourceKind_v296_tangyulin"].label, "图像与档案　digicoll.lib.berkeley.edu")
        shot("v296-geography-source", app)
    }

    @MainActor func testV296HuainanFamineShowsAppointmentDateVariants() {
        let app = openSearchEvent("淮南饥荒出现流民", id: "v296_huainan_famine")
        openEventGuide("v296_obj_famine", title: "淮南饥荒之后，扬州为何更换主帅", in: app)
        assertReadingText("编年七月记崔铉", also: "旧纪在八月", in: app)
        shot("v296-huainan-famine", app)
    }

    @MainActor func testV296ZhedongMutinyLeadsToKilnArchaeology() {
        let app = openSearchEvent("浙东军逐观察使李讷", id: "v296_zhedong_mutiny")
        XCTAssertTrue(app.staticTexts["大中九年七月（855）"].exists)
        openEventGuide("v296_obj_circuits", title: "浙东军乱后，军将和监军分别担什么责", in: app)
        assertReadingText("《旧唐书》却将李讷自华州授浙东列为大中十年正月", also: "大中九年七月", in: app)
        shot("v296-zhedong-dates", app)
        app.navigationBars.buttons.firstMatch.tap()
        openEventGuide("v54_obj_yueyao", title: "越窑秘色瓷", in: app)
        assertReadingText("带大中、咸通、中和年款的窑具", also: "堆积关系", in: app)
        shot("v296-yue-kiln", app)
        let disclosure = app.buttons["资料与出处"]
        reach(disclosure, in: app)
        disclosure.tap()
        let bottle = app.buttons["source_v296_bottle"]
        reach(bottle, in: app)
        XCTAssertTrue(app.staticTexts["sourceKind_v296_bottle"].label.contains("dpm.org.cn"))
        shot("v296-yue-museum-source", app)
    }

    @MainActor func testV296AppointmentLeadsToXiaoYeReading() {
        let app = openSearchEvent("萧邺相命拟而未发", id: "v296_appointment_changed")
        XCTAssertTrue(app.staticTexts["大中十年十一月（856）"].exists)
        openEventGuide("v296_obj_appointment", title: "一份宰相任命为何在传旨时改变", in: app)
        assertReadingText("旧纪记大中十一年六月萧邺拜相", also: "编年书七月", in: app)
        shot("v296-appointment-two-years", app)
        app.navigationBars.buttons.firstMatch.tap()
        let person = app.buttons["explore_t_xiaoye_tang"]
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "萧邺")
        openArticle(in: app)
        let section = app.staticTexts["衡州之前的进士与翰林经历"]
        reach(section, in: app)
        XCTAssertTrue(section.exists)
        shot("v296-xiao-ye-reader", app)
    }

    @MainActor func testV296EnvoyNeverReachesUyghurCourt() {
        let app = openSearchEvent("王端章册使阻于黑车子", id: "v296_huigu_return")
        XCTAssertTrue(app.staticTexts["大中十一年十月（857）"].exists)
        openEventGuide("v296_obj_diplomacy", title: "回鹘可汗有册命，使者为何未到", in: app)
        assertReadingText("旧纪还列副使与判官被贬", also: "这一使团未抵达", in: app)
        shot("v296-uyghur-envoy", app)
    }

    @MainActor func testV296OrdinationLinksSelectionCertificatesAndTravel() {
        let app = openSearchEvent("灵感、会善两寺设戒坛", id: "v296_ordination_platforms")
        openEventGuide("v296_obj_altars", title: "从州寺的一个僧缺走到戒坛", in: app)
        assertReadingText("两京各选大德十人主持", also: "给牒、遣还本州", in: app)
        shot("v296-ordination", app)
    }

    @MainActor func testV295WarehouseReliefShowsWhoQualifies() {
        let app = openSearchEvent("常平义仓按年核粮", id: "v295_granary_relief")
        XCTAssertTrue(app.staticTexts["大中六年四月（852）"].exists)
        shot("v295-warehouse-event", app)
        openEventGuide("v295_obj_grain", title: "灾年官仓怎样把粮给到贫户", in: app)
        assertReadingText("录事参军先核受灾人户多少", also: "富户不在", in: app)
        shot("v295-warehouse-eligibility", app)
    }

    @MainActor func testV295EstateTaxKeepsTheTwoAccounts() {
        let app = openSearchEvent("郑光赐田请免税", id: "v295_estate_tax")
        XCTAssertTrue(app.staticTexts["大中六年二至三月（852）"].exists)
        openEventGuide("v295_obj_estates", title: "郑光的赐庄为什么仍须纳税", in: app)
        assertReadingText("鄠县与云阳的庄田", also: "编年把争议写到三月", in: app)
        shot("v295-estate-records", app)
    }

    @MainActor func testV295DunhuangLandShowsParcelAndOtherSide() {
        let app = openSearchEvent("敦煌文书记沙州都营田检验荒地", id: "v295_shazhou_land")
        openEventGuide("v295_obj_lands", title: "一纸沙州营田牒里怎样写荒地", in: app)
        assertReadingText("沙州都营田李安定牒", also: "十五亩", in: app)
        shot("v295-dunhuang-parcel", app)
        assertReadingText("唐君盈申报户口田地状", also: "同号背面", in: app)
        shot("v295-dunhuang-land-register", app)
    }

    @MainActor func testV295DunhuangCensusDistinguishesRecordAndSurvey() {
        let app = openSearchEvent("敦煌后出抄帐文书追述癸酉年寺窟算会", id: "v295_monastery_census")
        XCTAssertTrue(app.staticTexts["大中七年（853）"].exists)
        openEventGuide("v295_obj_cave", title: "敦煌十六寺三禅窟怎样对账", in: app)
        assertReadingText("这件文书题年是863年", also: "癸酉年为853年", in: app)
        shot("v295-dunhuang-survey-dates", app)
        assertReadingText("Or.8210/S.1947", also: "背面存算会", in: app)
        shot("v295-dunhuang-survey-shelfmark", app)
    }

    @MainActor func testV295LegalCollectionsKeepTheTwoCompilersSeparate() {
        let app = openSearchEvent("张戣上《刑法统类》", id: "v295_zhang_kui_book")
        XCTAssertTrue(app.staticTexts["大中七年五月（853）"].exists)
        openEventGuide("v295_obj_law", title: "大中两部《刑法统类》怎样分辨", in: app)
        assertReadingText("条件相近者一千二百五十条", also: "一百二十一门", in: app)
        shot("v295-zhang-legal-collection", app)
    }

    @MainActor func testV295PoetBiographyOpensFromZizhou() {
        let app = openSearchEvent("东川梓州见李商隐幕府写作", id: "v295_zizhou_writing")
        let person = app.buttons["explore_t_lishangyin"]
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李商隐")
        openArticle(in: app)
        let section = app.staticTexts["令狐楚如何教他写表章"]
        reach(section, in: app)
        XCTAssertTrue(section.exists)
        shot("v295-li-shangyin-reader", app)
        openChapterSources("t_lishangyin_v295_1", in: app)
        let source = app.buttons["source_v295_poet"]
        reach(source, in: app)
        XCTAssertTrue(source.exists)
        shot("v295-li-shangyin-sources", app)
    }

    @MainActor func testV295CourtHistoriesKeepAuthorsAndGenresSeparate() {
        let app = openSearchEvent("魏謩等进《文宗实录》四十卷", id: "v295_wenzong_records")
        XCTAssertTrue(app.staticTexts["大中八年三月（854）"].exists)
        openEventGuide("v295_obj_books", title: "从《续会要》到《文宗实录》", in: app)
        assertReadingText("魏謩监修《文宗实录》", also: "会要与实录恰好都记四十卷", in: app)
        shot("v295-court-histories", app)
    }

    @MainActor private func openEventGuide(_ id: String, title: String, in app: XCUIApplication) {
        let guide = app.buttons["eventObject_\(id)"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts[title].waitForExistence(timeout: 8))
    }

    @MainActor private func assertReadingText(_ text: String, also expected: String, in app: XCUIApplication) {
        let paragraph = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", text)).firstMatch
        reach(paragraph, in: app)
        XCTAssertTrue(paragraph.label.contains(expected))
    }

    @MainActor func testV294LawBookKeepsBothCounts() {
        let app = openSearchEvent("刘瑑进《大中刑法统类》", id: "v294_legal_book_induction")
        XCTAssertTrue(app.staticTexts["大中五年四月（851）"].exists)
        shot("v294-law-event", app)
        let guide = app.buttons["eventObject_v294_obj_law"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["刘瑑的《大中刑法统类》怎样编成"].waitForExistence(timeout: 8))
        let evidence = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "二千一百六十五条")).firstMatch
        reach(evidence, in: app)
        XCTAssertTrue(evidence.label.contains("二千八百六十五条"))
        shot("v294-law-variants", app)
    }

    @MainActor func testV294CaseReportingConnectsToStoneGuide() {
        let app = openSearchEvent("刘蒙奏把十一件申案条目刻在州府", id: "v294_case_stone")
        XCTAssertTrue(app.staticTexts["大中四年七月（850）"].exists)
        let guide = app.buttons["eventObject_v294_obj_petitions"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["唐代州县判案怎样写成案牍"].waitForExistence(timeout: 8))
        let first = app.staticTexts["粉壁文字为何改刻石"]
        reach(first, in: app)
        XCTAssertTrue(first.exists)
        shot("v294-case-stone", app)
    }

    @MainActor func testV294GrainGuideShowsDifferenceBetweenLoadedAndLanded() {
        let app = openSearchEvent("裴休掌盐铁转运，调查江淮漕粮损耗", id: "v294_pei_transit")
        let guide = app.buttons["eventObject_v294_obj_boats"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["从江淮到渭仓，粮船损失怎样算"].waitForExistence(timeout: 8))
        let numbers = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "领使三年")).firstMatch
        reach(numbers, in: app)
        XCTAssertTrue(numbers.label.contains("每年到仓数"))
        shot("v294-grain", app)
    }

    @MainActor func testV294TempleLimitsConnectJuneJulyAndOctober() {
        let app = openSearchEvent("州府旧寺准完工，远县得一寺，乡村不再增设", id: "v294_temple_final")
        XCTAssertTrue(app.staticTexts["大中五年十月（851）"].exists)
        let guide = app.buttons["eventObject_v294_obj_temple"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["宣宗怎样限制州县再修新寺"].waitForExistence(timeout: 8))
        let july = app.staticTexts["七月先要求节省"]
        reach(july, in: app)
        XCTAssertTrue(july.exists)
        shot("v294-temple-limits", app)
    }

    @MainActor func testV294SunQiaoOpensDocumentReadingAndBiography() {
        let app = openSearchEvent("孙樵写《读开元杂报》，记校勘旧文书", id: "v294_news_reading")
        XCTAssertTrue(app.staticTexts["大中五年（851）"].exists)
        let guide = app.buttons["eventObject_v294_obj_news"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["孙樵怎样校读《开元杂报》"].waitForExistence(timeout: 8))
        shot("v294-gazette", app)
        app.navigationBars.buttons.firstMatch.tap()
        let person = app.buttons["explore_t_sunqiao_tang"]
        app.swipeUp()
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "孙樵")
        openArticle(in: app)
        let section = app.staticTexts["先从自序认一认孙樵"]
        reach(section, in: app)
        XCTAssertTrue(section.exists)
        shot("v294-sun-reader", app)
    }

    @MainActor func testV294PeiXiuSteleLinksToMuseumRubbingRecord() {
        let app = openSearchEvent("裴休撰书圭峰定慧禅师碑", id: "v294_zongmi_stele")
        XCTAssertTrue(app.staticTexts["大中九年（855）"].exists)
        let guide = app.buttons["eventObject_v294_obj_stele"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["故宫藏《圭峰定慧禅师碑》明拓"].waitForExistence(timeout: 8))
        shot("v294-stele", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v294_stele"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        XCTAssertTrue(app.staticTexts["sourceKind_v294_stele"].label.contains("dpm.org.cn"))
        shot("v294-stele-sources", app)
    }

    @MainActor func testV294LinghuAppointmentConnectsToHisFather() {
        let app = openSearchEvent("令狐绹由户部、翰林履历入相", id: "v294_ling_chancellor")
        XCTAssertTrue(app.staticTexts["大中四年十至十一月（850）"].exists)
        app.swipeUp()
        let person = app.buttons["explore_t_linghutao_tang"]
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "令狐绹")
        let relationships = app.buttons["category_relationships"]
        reach(relationships, in: app)
        relationships.tap()
        let father = app.buttons["parent_t_linghuchu"]
        XCTAssertTrue(father.waitForExistence(timeout: 5))
        XCTAssertTrue(father.label.contains("令狐楚"))
        shot("v294-linghu-family", app)
    }

    @MainActor func testV293ThreePrefecturesLeadToSeparateGuideFromShazhou() {
        let app = openSearchEvent("三州七关来降，陆耽奉使应接", id: "v293_pass_offer")
        XCTAssertTrue(app.staticTexts["大中三年正至二月（849）"].exists)
        shot("v293-three-prefectures", app)
        let guide = app.buttons["eventObject_v293_obj_passes"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["三州七关分几路接收"].waitForExistence(timeout: 8))
        let distinction = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "十一州图籍各有来路")).firstMatch
        reach(distinction, in: app)
        XCTAssertTrue(distinction.exists)
        shot("v293-pass-reading", app)
    }

    @MainActor func testV293ShazhouHasSeparateAccessionAndArtSources() {
        let app = openSearchEvent("唐廷在沙州置归义军", id: "v293_guiyi")
        XCTAssertTrue(app.staticTexts["大中五年十一月（851）"].exists)
        let guide = app.buttons["eventObject_v293_obj_shazhou"]
        reach(guide, in: app)
        guide.tap()
        let dates = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "851年张议潮遣兄")).firstMatch
        reach(dates, in: app)
        XCTAssertTrue(dates.label.contains("系十月"))
        shot("v293-shazhou-reading", app)
        app.navigationBars.buttons.firstMatch.tap()
        let mural = app.buttons["eventObject_v293_obj_cave156"]
        reach(mural, in: app)
        mural.tap()
        XCTAssertTrue(app.staticTexts["莫高窟第156窟的张议潮出行图"].waitForExistence(timeout: 8))
        shot("v293-mural-reading", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let institute = app.buttons["source_v293_cave156"]
        reach(institute, in: app)
        XCTAssertLessThan(institute.frame.maxY, app.tabBars.firstMatch.frame.minY)
        XCTAssertTrue(app.staticTexts["sourceKind_v293_cave156"].label.contains("dha.ac.cn"))
        shot("v293-mural-sources", app)
    }

    @MainActor func testV293SettlementGuideShowsLandAndHouseholdPolicy() {
        let app = openSearchEvent("三州七关招垦，五年内不课租税", id: "v293_land_relief")
        let guide = app.buttons["eventObject_v293_obj_settlement"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["边地如何耕种、通商与换防"].waitForExistence(timeout: 8))
        let letters = app.staticTexts["道路上的商旅与家信"]
        reach(letters, in: app)
        XCTAssertTrue(letters.exists)
        shot("v293-border-settlement", app)
    }

    @MainActor func testV293HongbianBiographyOpensFromShazhou() {
        let app = openSearchEvent("张议潮在沙州起事，遣人东行", id: "v293_shazhou_uprising")
        let person = app.buttons["explore_t_hongbian_dunhuang"]
        app.swipeUp()
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "洪辩")
        openArticle(in: app)
        let section = app.staticTexts["敦煌僧人洪辩的身世"]
        reach(section, in: app)
        XCTAssertTrue(section.exists)
        shot("v293-hongbian-reader", app)
    }

    @MainActor func testV293PrincessMarriageKeepsBothRecords() {
        let app = openSearchEvent("本纪记万寿公主出降，郑颢授驸马都尉", id: "v293_marriage_ann")
        XCTAssertTrue(app.staticTexts["大中四年二月（850）"].exists)
        let guide = app.buttons["eventObject_v293_obj_wedding"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["万寿公主的婚车为何改用铜饰"].waitForExistence(timeout: 8))
        let month = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "848年十一月记婚事")).firstMatch
        reach(month, in: app)
        XCTAssertTrue(month.label.contains("850年二月"))
        shot("v293-princess-wedding", app)
    }

    @MainActor func testV293PrincessFamilyConnectsFatherAndSpouse() {
        let app = openSearchEvent("本纪记万寿公主出降，郑颢授驸马都尉", id: "v293_marriage_ann")
        let person = app.buttons["explore_t_wanshou_princess"]
        app.swipeUp()
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "万寿公主")
        let relationships = app.buttons["category_relationships"]
        reach(relationships, in: app)
        relationships.tap()
        XCTAssertTrue(app.buttons["parent_t_xuanzong_late"].waitForExistence(timeout: 5))
        let spouse = app.buttons["spouse_t_zhenghao"]
        reach(spouse, in: app)
        XCTAssertTrue(spouse.label.contains("郑颢"))
        shot("v293-princess-family", app)
        spouse.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "郑颢")
    }

    @MainActor func testV293WeiDanSteleOpensLocalGovernmentReading() {
        let app = openSearchEvent("周墀举江西韦丹，杜牧受命撰遗爱碑", id: "v293_wei_dan_stele")
        XCTAssertTrue(app.staticTexts["大中三年正月20日（849）"].exists)
        let guide = app.buttons["eventObject_v293_obj_wei_dan"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["杜牧怎样为江西治水与修屋立碑"].waitForExistence(timeout: 8))
        let houses = app.staticTexts["洪州的办法很具体"]
        reach(houses, in: app)
        XCTAssertTrue(houses.exists)
        shot("v293-wei-dan", app)
    }

    @MainActor func testV292SuccessionKeepsAccessionAndDeathSeparate() {
        let app = openSearchEvent("编年记宣宗丁卯即位", id: "v292_enthronement")
        XCTAssertTrue(app.staticTexts["会昌六年三月26日（846）"].exists)
        shot("v292-accession", app)
        let guide = app.buttons["eventObject_v292_obj_handoff"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["皇太叔怎样接掌军国政事"].waitForExistence(timeout: 8))
        let death = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "至甲子，武宗去世")).firstMatch
        reach(death, in: app)
        XCTAssertTrue(death.exists)
        shot("v292-succession-guide", app)
    }

    @MainActor func testV292TempleEdictsSeparateCapitalAndProvincialRepair() {
        let app = openSearchEvent("诏准州府旧寺依条件复修住持", id: "v292_temple_provinces")
        XCTAssertTrue(app.staticTexts["大中元年闰三月（847）"].exists)
        let guide = app.buttons["eventObject_v292_obj_restore"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["宣宗复寺分几步"].waitForExistence(timeout: 8))
        let capital = app.staticTexts["会昌六年先调整京师"]
        reach(capital, in: app)
        XCTAssertTrue(capital.exists)
        shot("v292-temple-edicts", app)
    }

    @MainActor func testV292LongdongLinksToMuseumResearch() {
        let app = openSearchEvent("荣县龙洞弥勒像记题作会昌七年", id: "v292_longdong_inscription")
        XCTAssertTrue(app.staticTexts["大中元年二月10日（847）"].exists)
        let guide = app.buttons["eventObject_v292_obj_longdong"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["荣县龙洞题记为何写会昌七年"].waitForExistence(timeout: 8))
        reach(app.staticTexts["再对读两个纪年"], in: app)
        shot("v292-longdong-guide", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v292_longdong"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        XCTAssertTrue(app.staticTexts["sourceKind_v292_longdong"].label.contains("dpm.org.cn"))
        shot("v292-longdong-sources", app)
    }

    @MainActor func testV292CashOrdersSeparatePayAndCirculation() {
        let app = openSearchEvent("官俸用钱调整从三月一日起算", id: "v292_cash_pay")
        XCTAssertTrue(app.staticTexts["会昌六年三月1日（846）"].exists)
        let guide = app.buttons["eventObject_v292_obj_cash"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["会昌末钱令如何落地"].waitForExistence(timeout: 8))
        let circulation = app.staticTexts["拟改何时通行的旧钱"]
        reach(circulation, in: app)
        XCTAssertTrue(circulation.exists)
        shot("v292-cash-guide", app)
    }

    @MainActor func testV292DuanlingCanBeFoundInSearch() {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("唐武宗端陵")
        let tomb = app.buttons["search_tomb_v292_duanling"]
        guard tomb.waitForExistence(timeout: 10) else { return XCTFail("唐武宗端陵未显示在搜索结果中") }
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["陵寝与历史"].waitForExistence(timeout: 8))
        let location = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "三原县徐木原")).firstMatch
        reach(location, in: app)
        XCTAssertTrue(location.exists)
        shot("v292-duanling", app)
    }

    @MainActor func testV292EnninArrivalKeepsAshoreAndLodgingSeparate() {
        let app = openSearchEvent("圆仁在博多入住鸿胪馆", id: "v292_ennin_lodges")
        XCTAssertTrue(app.staticTexts["大中元年九月19日（847）"].exists)
        let guide = app.buttons["eventObject_v292_obj_route"]
        reach(guide, in: app)
        guide.tap()
        XCTAssertTrue(app.staticTexts["圆仁最后一次出海怎样成行"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["典籍文书"].exists)
        let arrival = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "十九日方入住鸿胪馆")).firstMatch
        reach(arrival, in: app)
        XCTAssertTrue(arrival.label.contains("十日在日本肥前松浦"))
        shot("v292-ennin-arrival", app)
    }

    @MainActor func testV292WuRunaPetitionOpensBiography() {
        let app = openSearchEvent("吴汝纳申诉，请召原覆按官对辨", id: "v292_wu_petition")
        XCTAssertTrue(app.staticTexts["大中元年九月（847）"].exists)
        let person = app.buttons["explore_t_wuruna"]
        app.swipeUp()
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "吴汝纳")
        openArticle(in: app)
        let section = app.staticTexts["吴湘案之前可知的任职"]
        reach(section, in: app)
        XCTAssertTrue(section.exists)
        shot("v292-wuruna-reader", app)
    }

    @MainActor func testV291TempleCensusLinksToSeparateDecreeStages() {
        let app = openSearchEvent("祠部清查寺院、兰若与僧尼", id: "v291_temple_census")
        XCTAssertTrue(app.staticTexts["会昌五年四至五月（845）"].exists)
        shot("v291-census-event", app)
        let reading = app.buttons["eventObject_v291_obj_policy"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["寺院如何从清查走到并省"].waitForExistence(timeout: 8))
        let limit = app.staticTexts["两京分别保留多少"]
        reach(limit, in: app)
        XCTAssertTrue(limit.exists)
        let names = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "西明、庄严")).firstMatch
        XCTAssertTrue(names.exists)
        shot("v291-census-reading", app)
    }

    @MainActor func testV291TempleTotalsKeepBothLandReadings() {
        let app = openSearchEvent("会昌八月制书公布拆寺", id: "v291_decree_totals")
        XCTAssertTrue(app.staticTexts["会昌五年八月（845）"].exists)
        let reading = app.buttons["eventObject_v291_obj_totals"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["会昌制书中的数字能读出什么"].waitForExistence(timeout: 8))
        let land = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "数千万顷")).firstMatch
        reach(land, in: app)
        XCTAssertTrue(land.label.contains("约数千顷"))
        shot("v291-land-figures", app)
    }

    @MainActor func testV291CopperOrderConnectsCoinAndMuseumRecord() {
        let app = openSearchEvent("废寺铜像与钟磬交盐铁使铸钱", id: "v291_mint_order")
        XCTAssertTrue(app.staticTexts["会昌五年七月（845）"].exists)
        let coin = app.buttons["eventObject_v291_obj_coin"]
        reach(coin, in: app)
        coin.tap()
        XCTAssertTrue(app.staticTexts["会昌开元通宝"].waitForExistence(timeout: 8))
        reach(app.staticTexts["钱面和钱背分别看什么"], in: app)
        shot("v291-coin-reading", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v291_mint"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        XCTAssertTrue(app.staticTexts["sourceKind_v291_mint"].label.contains("shanghaimuseum.net"))
        shot("v291-coin-sources", app)
    }

    @MainActor func testV291EnninDepartureConnectsDepartureAndCoastalWait() {
        let app = openSearchEvent("圆仁从春明门离开长安", id: "v291_ennin_leaves")
        XCTAssertTrue(app.staticTexts["会昌五年五月15日（845）"].exists)
        let reading = app.buttons["eventObject_v291_obj_journey"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["圆仁离开长安，如何把经书带到海边"].waitForExistence(timeout: 8))
        let travel = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "847年才渡海归国")).firstMatch
        reach(travel, in: app)
        XCTAssertTrue(travel.exists)
        shot("v291-journey-reading", app)
    }

    @MainActor func testV291CareHousesExplainsHowMealsWereFunded() {
        let app = openSearchEvent("朝廷给悲田养病坊寺田作粥料", id: "v291_care_houses")
        XCTAssertTrue(app.staticTexts["会昌五年十一月（845）"].exists)
        shot("v291-care-event", app)
        let reading = app.buttons["eventObject_v291_obj_welfare"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["僧尼还俗后，谁来维持养病坊"].waitForExistence(timeout: 8))
        let rations = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "七至十顷")).firstMatch
        reach(rations, in: app)
        XCTAssertTrue(rations.label.contains("粥料支给"))
        shot("v291-care-reading", app)
    }

    @MainActor func testV291WuXiangReviewOpensHisBiography() {
        let app = openSearchEvent("御史覆按吴湘案", id: "v291_xiang_review")
        XCTAssertTrue(app.staticTexts["会昌五年二月（845）"].exists)
        let person = app.buttons["explore_t_wuxiang_jiangdu"]
        app.swipeUp()
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "吴湘")
        openArticle(in: app)
        let section = app.staticTexts["吴湘的家世和江都任职"]
        reach(section, in: app)
        XCTAssertTrue(section.exists)
        shot("v291-wuxiang-reading", app)
    }

    @MainActor func testV290TaiyuanSeparatesMutinyFromSupplyDispute() {
        let app = openSearchEvent("杨弁率军士据太原", id: "v290_yang_mutiny")
        XCTAssertTrue(app.staticTexts["会昌四年正月1日（844）"].exists)
        shot("v290-taiyuan-event", app)
        let reading = app.buttons["eventObject_v290_obj_taiyuan"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["从少发一匹绢到太原兵变"].waitForExistence(timeout: 8))
        let families = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "殃及家人")).firstMatch
        reach(families, in: app)
        XCTAssertTrue(families.label.contains("正月收城"))
        shot("v290-taiyuan-reading", app)
    }

    @MainActor func testV290ZhaoyiReliefDistinguishesPrefecturesFromRoute() {
        let app = openSearchEvent("昭义五州给复一年", id: "v290_relief_orders")
        XCTAssertTrue(app.staticTexts["会昌四年八月（844）"].exists)
        let reading = app.buttons["eventObject_v290_obj_relief"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["昭义战后，哪些赋税和差役得到减免"].waitForExistence(timeout: 8))
        let body = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "免军队所过州县当年秋税")).firstMatch
        reach(body, in: app)
        XCTAssertTrue(body.label.contains("回乡务农"))
        shot("v290-relief-reading", app)
    }

    @MainActor func testV290OfficialCountShowsBothNumbersAndLinkedBiography() {
        let app = openSearchEvent("柳仲郢核减官额", id: "v290_posts_audit")
        XCTAssertTrue(app.staticTexts["会昌四年六月至七月（844）"].exists)
        let count = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "一千二百一十四员")).firstMatch
        XCTAssertTrue(count.label.contains("一千一百一十四员"))
        shot("v290-official-count", app)
        let person = app.buttons["explore_t_liuzhongying"]
        app.swipeUp()
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "柳仲郢")
        openArticle(in: app)
        let section = app.staticTexts["从江夏幕府进入御史台"]
        reach(section, in: app)
        XCTAssertTrue(section.exists)
        shot("v290-liu-reading", app)
    }

    @MainActor func testV290ThreePrefecturesShowsDistinctRecipients() {
        let app = openSearchEvent("邢州闭城改向成德请降", id: "v290_xing_defects")
        XCTAssertTrue(app.staticTexts["会昌四年七月及闰七月（844）"].exists)
        let reading = app.buttons["eventObject_v290_obj_three"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["邢、洺、磁三州为什么相继归降"].waitForExistence(timeout: 8))
        let body = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "折成绢价取十分之二")).firstMatch
        reach(body, in: app)
        XCTAssertTrue(body.label.contains("磁州安玉"))
        shot("v290-three-reading", app)
    }

    @MainActor func testV290TempleFestivalLinksEnninDiarySource() {
        let app = openSearchEvent("圆仁记长安寺院七月供品移往兴唐观", id: "v290_festival_offerings")
        XCTAssertTrue(app.staticTexts["会昌四年七月15日（844）"].exists)
        let reading = app.buttons["eventObject_v290_obj_temples"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["会昌四年的钟声、巡礼与七月供养"].waitForExistence(timeout: 8))
        shot("v290-temple-reading", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let diary = app.buttons["source_v287_diary4"]
        reach(diary, in: app)
        XCTAssertLessThan(diary.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v290-temple-sources", app)
    }

    @MainActor func testV290DuMuCongratulationsLinksOriginalWork() {
        let app = openSearchEvent("杜牧作《贺中书门下平泽潞启》", id: "v290_dumu_congratulates")
        let reading = app.buttons["eventObject_v290_obj_writing"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["从杜牧的贺启看晚唐怎样书写战功"].waitForExistence(timeout: 8))
        shot("v290-dumu-reading", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let original = app.buttons["source_v290_congratulations"]
        reach(original, in: app)
        XCTAssertLessThan(original.frame.maxY, app.tabBars.firstMatch.frame.minY)
        XCTAssertEqual(app.staticTexts["sourceKind_v290_congratulations"].label, "古籍转录　shidianguji.com")
    }

    @MainActor func testV289PrincessReturnShowsConflictingMonthsAndTitles() {
        let app = openSearchEvent("太和公主入长安", id: "v289_prin_return")
        XCTAssertTrue(app.staticTexts["会昌三年二至三月（843）"].exists)
        shot("v289-princess-event", app)
        let reading = app.buttons["eventObject_v289_obj_home"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["太和公主归朝，三段行程与两个封号写法"].waitForExistence(timeout: 8))
        let passage = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "安定大长公主")).firstMatch
        reach(passage, in: app)
        XCTAssertTrue(passage.label.contains("定安公主"))
        shot("v289-princess-titles", app)
    }

    @MainActor func testV289ZhaoyiSuccessionOpensLiuZhenBiography() {
        let app = openSearchEvent("刘稹请领昭义", id: "v289_zhen_claim")
        XCTAssertTrue(app.staticTexts["会昌三年四至五月（843）"].exists)
        let person = app.buttons["explore_t_liuzhen_zhaoyi"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "刘稹")
        shot("v289-liu-profile", app)
        openArticle(in: app)
        let section = app.staticTexts["刘稹在昭义刘氏家族中的位置"]
        reach(section, in: app)
        XCTAssertTrue(section.exists)
        shot("v289-liu-reading", app)
    }

    @MainActor func testV289CampaignEdictLinksCivilianRulesAndSource() {
        let app = openSearchEvent("讨刘稹制申明保护民居", id: "v289_edict")
        XCTAssertTrue(app.staticTexts["会昌三年九月（843）"].exists)
        let reading = app.buttons["eventObject_v289_obj_orders"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["《讨刘稹制》怎样约束入境官军"].waitForExistence(timeout: 8))
        let rules = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "对桑麻田苗另有约束")).firstMatch
        reach(rules, in: app)
        shot("v289-edict-reading", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let edict = app.buttons["source_v289_edict"]
        reach(edict, in: app)
        XCTAssertLessThan(edict.frame.maxY, app.tabBars.firstMatch.frame.minY)
        XCTAssertEqual(app.staticTexts["sourceKind_v289_edict"].label, "古籍转录　shidianguji.com")
        shot("v289-edict-sources", app)
    }

    @MainActor func testV289EnninDiaryConnectsHouseholdAndBurial() {
        let app = openSearchEvent("圆仁具牒登记寺中同住", id: "v289_en_report")
        XCTAssertTrue(app.staticTexts["会昌三年七月2日（843）"].exists)
        shot("v289-diary-event", app)
        let reading = app.buttons["eventObject_v289_obj_diary"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["圆仁日记里的长安寺院和居住文书"].waitForExistence(timeout: 8))
        let burial = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "春明门外")).firstMatch
        reach(burial, in: app)
        XCTAssertTrue(burial.exists)
        XCTAssertFalse(app.staticTexts["阅读线索"].exists)
        shot("v289-diary-reading", app)
    }

    @MainActor func testV289TaiyuanPayShowsMusterAndActualAllowance() {
        let app = openSearchEvent("太原出征军士例给两匹绢", id: "v289_taiyuan_pay")
        XCTAssertTrue(app.staticTexts["会昌三年十二月（843—844）"].exists)
        let reading = app.buttons["eventObject_v289_obj_pay"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["太原兵出征前为何只发一匹绢"].waitForExistence(timeout: 8))
        let pay = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "应给两匹，实给一匹")).firstMatch
        reach(pay, in: app)
        XCTAssertTrue(pay.exists)
        shot("v289-taiyuan-reading", app)
    }

    @MainActor func testV288FrontierReliefDistinguishesGrantFromPurchase() {
        let app = openSearchEvent("回鹘赈粮先议三万斛", id: "v288_relief_grain")
        XCTAssertTrue(app.staticTexts["会昌元年闰九月（841）"].exists)
        shot("v288-grain-event", app)
        let reading = app.buttons["eventObject_v288_obj_food"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["天德、振武的粮食交涉"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "籴粮三千石")).firstMatch, in: app)
        shot("v288-grain-reading", app)
    }

    @MainActor func testV288PrincessCorrespondenceLinksToOriginalLetter() {
        let app = openSearchEvent("乌介册礼未行", id: "v288_envoy_halted")
        XCTAssertTrue(app.staticTexts["会昌二年三月（842）"].exists)
        let reading = app.buttons["eventObject_v288_obj_letters"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["太和公主传出的消息与唐廷回书"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "拒借振武驻城")).firstMatch, in: app)
        shot("v288-princess-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let letter = app.buttons["source_v288_letter"]
        app.swipeUp()
        reach(letter, in: app)
        XCTAssertLessThan(letter.frame.maxY, app.tabBars.firstMatch.frame.minY)
        XCTAssertEqual(app.staticTexts["sourceKind_v288_letter"].label, "古籍转录　shidianguji.com")
        shot("v288-princess-sources", app)
    }

    @MainActor func testV288WenmosiNameLinksToHisBiography() {
        let app = openSearchEvent("朝廷赐嗢没斯姓名李思忠", id: "v288_wenmo_name")
        XCTAssertTrue(app.staticTexts["会昌二年六至八月（842）"].exists)
        let person = app.buttons["explore_t_wenmosi"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "嗢没斯")
        shot("v288-wenmosi-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["嗢没斯为何先到天德一带"], in: app)
        shot("v288-wenmosi-reading", app)
    }

    @MainActor func testV288LulongAppointmentOpensSuccessionReading() {
        let app = openSearchEvent("张仲武获朝廷委任", id: "v288_lulong_appointed")
        XCTAssertTrue(app.staticTexts["会昌二年正月（842）"].exists)
        let reading = app.buttons["eventObject_v288_obj_lulong"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["卢龙换帅与张仲武的任命"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "张绛与时为雄武军使的张仲武")).firstMatch, in: app)
        shot("v288-lulong-reading", app)
    }

    @MainActor func testV288SalaryAdvanceOpensCountyFinanceReading() {
        let app = openSearchEvent("边远州县新任官可预借", id: "v288_wage_advance")
        XCTAssertTrue(app.staticTexts["会昌二年二月（842）"].exists)
        let reading = app.buttons["eventObject_v288_obj_pay"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["边远州县官为什么要预借俸钱"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "预借两个月的加给")).firstMatch, in: app)
        shot("v288-salary-reading", app)
    }

    @MainActor func testV288RecordRevisionShowsOldCopyRetention() {
        let app = openSearchEvent("命保存旧本", id: "v288_remake_records")
        XCTAssertTrue(app.staticTexts["会昌元年四月（841）"].exists)
        let reading = app.buttons["eventObject_v288_obj_archives"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["《宪宗实录》为何重修，又怎样取材"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "待新本完成一同进呈")).firstMatch, in: app)
        shot("v288-archives-reading", app)
    }

    @MainActor func testV287SuccessionReadingKeepsAppointmentAndInvestitureSeparate() {
        let app = openSearchEvent("被立为皇太弟，李成美复为陈王", id: "v287_younger_heir")
        XCTAssertTrue(app.staticTexts["开成五年正月2日（840）"].exists)
        shot("v287-succession-event", app)
        let reading = app.buttons["eventObject_v287_obj_handoff"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["从陈王立储到皇太弟承统"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "十四日受册")).firstMatch, in: app)
        shot("v287-succession-reading", app)
    }

    @MainActor func testV287ChenPrinceCanBeReadFromHeirAppointment() {
        let app = openSearchEvent("诏立侄儿李成美", id: "v287_cheng_heir")
        XCTAssertTrue(app.staticTexts["开成四年十月（839）"].exists)
        let person = app.buttons["explore_t_lichengmei"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李成美")
        shot("v287-chengmei-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["陈王与文宗是什么关系"], in: app)
        shot("v287-chengmei-reading", app)
    }

    @MainActor func testV287CrownPrinceDeathOpensDatedLament() {
        let app = openSearchEvent("太子李永在少阳院去世", id: "v287_yong_dies")
        XCTAssertTrue(app.staticTexts["开成三年十月16日（838）"].exists)
        let reading = app.buttons["eventObject_v287_obj_lament"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["《庄恪太子哀册文》"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "十二月十二日葬于骊山北原")).firstMatch, in: app)
        shot("v287-lament-reading", app)
    }

    @MainActor func testV287EnninCatalogueLinksToKyotoCollection() {
        let app = openSearchEvent("圆仁编报在扬州求得", id: "v287_en_inventory")
        let reading = app.buttons["eventObject_v287_obj_ennin"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["圆仁承和五年求法目录"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "137部201卷")).firstMatch, in: app)
        shot("v287-ennin-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v287_catalog"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        XCTAssertEqual(app.staticTexts["sourceKind_v287_catalog"].label, "文博机构　emuseum.nich.go.jp")
        XCTAssertEqual(app.staticTexts["sourceKind_v287_culture"].label, "公共机构　online.bunka.go.jp")
        XCTAssertEqual(app.staticTexts["sourceKind_v287_diary"].label, "古籍转录　deerpark.app")
        shot("v287-ennin-sources", app)
    }

    @MainActor func testV287LiYongLinksToHisMother() {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李永")
        let result = app.buttons["search_person_t_liyong_wenzong"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()

        let relationships = app.buttons["category_relationships"]
        reach(relationships, in: app)
        relationships.tap()
        let mother = app.buttons["parent_t_wangdefei_wenzong"]
        reach(mother, in: app)
        XCTAssertTrue(mother.label.contains("母亲"))
        shot("v287-yong-family", app)
        mother.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "王德妃")
    }

    @MainActor func testV287ZhanglingCanBeFoundInSearch() {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("唐文宗章陵")
        let tomb = app.buttons["search_tomb_v287_tomb_zhangling"]
        XCTAssertTrue(tomb.waitForExistence(timeout: 10))
        reach(tomb, in: app)
        tomb.tap()
        XCTAssertTrue(app.staticTexts["陵寝与历史"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "富平天乳山")).firstMatch, in: app)
        shot("v287-zhangling", app)
    }

    @MainActor func testV287LocustReliefConnectsToCountyReports() {
        let app = openSearchEvent("上年蝗灾地区免欠赋", id: "v287_grain_loan")
        XCTAssertTrue(app.staticTexts["开成三年正月（838）"].exists)
        let reading = app.buttons["eventObject_v287_obj_famine"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["开成末年的州县报灾与赈贷"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "可用本处常平仓赈贷")).firstMatch, in: app)
        shot("v287-relief", app)
    }

    @MainActor func testV286PosthumousRestorationLinksToCaseAndAftermath() {
        let app = openSearchEvent("宋申锡身后获恢复官爵", id: "v286_song_restore")
        XCTAssertTrue(app.staticTexts["开成元年九月（836）"].exists)
        shot("v286-restoration-event", app)
        let reading = app.buttons["eventObject_v286_obj_after"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["甘露之后，哪些人获收葬或追复"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "令狐楚请求收葬")).firstMatch, in: app)
        shot("v286-restoration-reading", app)
    }

    @MainActor func testV286StoneCompletionShowsDistinctCountsAndMuseum() {
        let app = openSearchEvent("开成石经》刻成", id: "v43t_kaicheng_stone")
        XCTAssertTrue(app.staticTexts["开成二年十月（837）"].exists)
        let artifact = app.buttons["eventObject_v43t_kaicheng_object"]
        reach(artifact, in: app)
        artifact.tap()
        XCTAssertTrue(app.staticTexts["开成石经"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "共114石")).firstMatch, in: app)
        shot("v286-stone-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v286_museum"]
        app.swipeUp()
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v286-stone-sources", app)
    }

    @MainActor func testV286SurplusReturnsLinkToLocalRelief() {
        let app = openSearchEvent("朝廷退还湖南羡余", id: "v286_huinan_return")
        XCTAssertTrue(app.staticTexts["开成元年闰五月（836）"].exists)
        let reading = app.buttons["eventObject_v286_obj_grain"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["开成初年，租税、仓粮和蝗旱"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "所进钱收入河阴院")).firstMatch, in: app)
        shot("v286-grain-reading", app)
    }

    @MainActor func testV286MilitaryFinanceOpensMemorialReading() {
        let app = openSearchEvent("王彦威进《供军图》", id: "v286_supply_map")
        XCTAssertTrue(app.staticTexts["开成二年正月（837）"].exists)
        let reading = app.buttons["eventObject_v286_obj_fees"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["《供军图》里的军费账怎样读"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "中央度支供给的军众约四十万")).firstMatch, in: app)
        shot("v286-military-finance", app)
    }

    @MainActor func testV286GuangzhouAppointmentLinksToLuJunBiography() {
        let app = openSearchEvent("卢钧由华州转任广州", id: "v286_lu_lingnan")
        XCTAssertTrue(app.staticTexts["开成元年十二月（836—837）"].exists)
        let person = app.buttons["explore_t_lujun_tang"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "卢钧")
        shot("v286-lu-jun-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["进士之后如何进言和任州官"], in: app)
        shot("v286-lu-jun-reading", app)
    }

    @MainActor func testV285DepositionLinksToEvidenceAndContext() {
        let app = openSearchEvent("王涯在拘讯中写供状", id: "v285_ya_statement")
        XCTAssertTrue(app.staticTexts["太和九年十一月（835）"].exists)
        shot("v285-deposition-event", app)
        let reading = app.buttons["eventObject_v285_obj_ganlu"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["甘露之变与事后的审讯"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "受酷讯后形成")).firstMatch, in: app)
        shot("v285-deposition-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let chronicle = app.buttons["source_v285_chron"]
        app.swipeUp()
        reach(chronicle, in: app)
        XCTAssertLessThan(chronicle.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v285-deposition-sources", app)
    }

    @MainActor func testV285CouncilAppointmentLinksToLiShi() {
        let app = openSearchEvent("郑覃、李石相继入相", id: "v285_new_council")
        XCTAssertTrue(app.staticTexts["太和九年十一月（835）"].exists)
        let person = app.buttons["explore_t_lishi_wenzong"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李石")
        shot("v285-li-shi-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["李石为什么熟悉军府与钱粮"], in: app)
        shot("v285-li-shi-reading", app)
    }

    @MainActor func testV285TeaReversalHasASeparateDate() {
        let app = openSearchEvent("令狐楚奏停新榷茶", id: "v285_tea_stopped")
        XCTAssertTrue(app.staticTexts["太和九年十二月（835—836）"].exists)
        let reading = app.buttons["eventObject_v285_obj_tea"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["太和九年茶法一改一罢"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "太和九年的新一轮强化")).firstMatch, in: app)
        shot("v285-tea-reading", app)
    }

    @MainActor func testV285CapitalDisturbanceHasItsOwnReading() {
        let app = openSearchEvent("坊市因传言再度惊扰", id: "v285_capital_unease")
        XCTAssertTrue(app.staticTexts["太和九年十二月（835—836）"].exists)
        let reading = app.buttons["eventObject_v285_obj_capital"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["甘露事变后朝务与长安坊市"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "事变后的又一次惊扰")).firstMatch, in: app)
        shot("v285-capital-reading", app)
    }

    @MainActor func testV285ExamReversalLinksToEarlierReform() {
        let app = openSearchEvent("贡院奏请恢复进士试诗赋", id: "v285_exam_back")
        let reading = app.buttons["eventObject_v285_obj_exam"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["停诗赋之后，贡院为何恢复试诗赋"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "因旱暂罢诸色选举")).firstMatch, in: app)
        shot("v285-exam-reading", app)
    }

    @MainActor func testV284HeirCeremonyLinksToLiYongReading() {
        let app = openSearchEvent("在宣政殿正式册命李永", id: "v284_heir_ceremony")
        XCTAssertTrue(app.staticTexts["太和七年八月（833）"].exists)
        shot("v284-heir-event", app)

        let person = app.buttons["explore_t_liyong_wenzong"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李永")
        shot("v284-heir-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["鲁王是怎样的身份"], in: app)
        shot("v284-heir-reading", app)
    }

    @MainActor func testV284SchoolDecreeLeadsToStoneInscription() {
        let app = openSearchEvent("诏设五经博士", id: "v284_school_decree")
        let object = app.buttons["eventObject_v43t_kaicheng_object"]
        reach(object, in: app)
        object.tap()
        XCTAssertTrue(app.staticTexts["开成石经"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "837年刻成")).firstMatch, in: app)
        shot("v284-stone-reading", app)
    }

    @MainActor func testV284ExamChangeKeepsChronicleAndAnnalsEvidence() {
        let app = openSearchEvent("进士试法变更", id: "v284_exam_change")
        let reading = app.buttons["eventObject_v284_obj_school"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["册太子诏里的国学与进士试法"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "略问大义")).firstMatch, in: app)
        shot("v284-school-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v284_stone"]
        app.swipeUp()
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v284-school-sources", app)
    }

    @MainActor func testV284TianpingRemittanceSeparatesTwoRegions() {
        let app = openSearchEvent("天平三州自太和七年起岁供", id: "v284_tianping_remit")
        let reading = app.buttons["eventObject_v284_obj_tax"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["天平与平卢怎样重新向中央上供"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "粟五万石")).firstMatch, in: app)
        shot("v284-tax-reading", app)
    }

    @MainActor func testV284SpringTeaLinksToRuralWorkReading() {
        let app = openSearchEvent("吴蜀贡新茶改在立春后", id: "v284_tea_spring")
        let reading = app.buttons["eventObject_v284_obj_farm_work"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["贡茶改期、停监牧与河阳渠堰"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不宜扩展为禁止民间冬季生产")).firstMatch, in: app)
        shot("v284-tea-reading", app)
    }

    @MainActor func testV283SongCasePreservesReviewRequestAndDisposition() {
        let app = openSearchEvent("请交法司覆核宋申锡案", id: "v283_cui_review")
        XCTAssertTrue(app.staticTexts["太和五年二至三月（831）"].exists)
        shot("v283-song-event", app)
        let reading = app.buttons["eventObject_v283_obj_song_case"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["宋申锡案与法司复核之请"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "完整外廷重审")).firstMatch, in: app)
        shot("v283-song-reading", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let biography = app.buttons["source_v283_song"]
        reach(biography, in: app)
        XCTAssertLessThan(biography.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v283-song-sources", app)
    }

    @MainActor func testV283XingyuanAppointmentOpensWenZaoBiography() {
        let app = openSearchEvent("任温造接管兴元", id: "v283_zao_appointed")
        XCTAssertTrue(app.staticTexts["太和四年二月（830）"].exists)
        let person = app.buttons["explore_t_wenzao_tang"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "温造")
        shot("v283-xingyuan-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["他怎样由使府进入监察"], in: app)
        shot("v283-xingyuan-reading", app)
    }

    @MainActor func testV283ShuReturneesShowsLimitedReportedCount() {
        let app = openSearchEvent("南诏放还蜀人", id: "v283_shu_return")
        XCTAssertTrue(app.staticTexts["太和五年五月（831）"].exists)
        shot("v283-returnees-event", app)
        let reading = app.buttons["eventObject_v283_obj_returnees"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["李德裕奏报南诏放还蜀人"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "没有前后同口径的名单")).firstMatch, in: app)
        shot("v283-returnees-reading", app)
    }

    @MainActor func testV283GranariesDistinguishTextilePurchaseAndLoans() {
        let app = openSearchEvent("内库绫绢给户部和籴", id: "v283_textile_buy")
        let reading = app.buttons["eventObject_v283_obj_granaries"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["太和四、五年的赈粮、和籴与义仓"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "舒州水灾则下诏从义仓贷给")).firstMatch, in: app)
        shot("v283-granaries-reading", app)
    }

    @MainActor func testV283WeizhouKeepsBothMonthsAndRecordsHandOver() {
        let app = openSearchEvent("维州副使悉怛谋请降", id: "v283_weizhou_surrender")
        XCTAssertTrue(app.staticTexts["太和五年八至九月（831）"].exists)
        shot("v283-weizhou-event", app)
        let reading = app.buttons["eventObject_v283_obj_weizhou"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["维州请降、退城与交还悉怛谋"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "将悉怛谋及随来者交还")).firstMatch, in: app)
        shot("v283-weizhou-reading", app)
    }

    @MainActor func testV282HenghaiSurrenderShowsDifferingDatesAndSources() {
        let app = openSearchEvent("柏耆入沧州带走李同捷", id: "v282_bo_seizes")
        XCTAssertTrue(app.staticTexts["太和三年四至五月（829）"].exists)
        shot("v282-henghai-event", app)
        let reading = app.buttons["eventObject_v282_obj_henghai_end"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["横海请降、接管与柏耆获罪"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "编年系于四月，文宗纪记于五月")).firstMatch, in: app)
        shot("v282-henghai-reading", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let chronicle = app.buttons["source_v282_chron"]
        reach(chronicle, in: app)
        XCTAssertLessThan(chronicle.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v282-henghai-sources", app)
    }

    @MainActor func testV282WeiboInterimAppointmentOpensHeBiography() {
        let app = openSearchEvent("何进滔被推暂领魏博", id: "v282_he_interim")
        XCTAssertTrue(app.staticTexts["太和三年六月（829）"].exists)
        let person = app.buttons["explore_t_hejintao"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "何进滔")
        shot("v282-weibo-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["何进滔怎样进入魏博军府"], in: app)
        shot("v282-weibo-reading", app)
    }

    @MainActor func testV282ChengduDistinguishesOuterWallAndInnerStronghold() {
        let app = openSearchEvent("南诏军进入成都外郭", id: "v282_chengdu")
        XCTAssertTrue(app.staticTexts["太和三年十二月（829—830）"].exists)
        shot("v282-chengdu-event", app)
        let reading = app.buttons["eventObject_v282_obj_chengdu"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["南诏军入成都外郭与东川交涉"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "人口、工匠与财物被掳")).firstMatch, in: app)
        shot("v282-chengdu-reading", app)
    }

    @MainActor func testV282CangzhouRecoverySeparatesCattleRequestFromFunds() {
        let app = openSearchEvent("殷侑到镇招徕流散居民", id: "v282_rehabilitate")
        let reading = app.buttons["eventObject_v282_obj_recovery"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["殷侑与沧州战后复耕"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "一个数字是请求")).firstMatch, in: app)
        shot("v282-recovery-reading", app)
    }

    @MainActor func testV281CourtCutsOpenDecreeAndSource() {
        let app = openSearchEvent("文宗诏遣放无职掌宫人", id: "v281_court_release")
        XCTAssertTrue(app.staticTexts["宝历二年十二月（826—827）"].exists)
        let reading = app.buttons["eventObject_v281_obj_court"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["文宗初诏中的宫人、教坊与供给"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "名额，编年作约数")).firstMatch, in: app)
        shot("v281-court-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let decree = app.buttons["source_v280_wen"]
        reach(decree, in: app)
        XCTAssertLessThan(decree.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v281-court-sources", app)
    }

    @MainActor func testV281ExamResultOpensLiuFenBiography() {
        let app = openSearchEvent("刘蕡落第", id: "v281_exam_result")
        XCTAssertTrue(app.staticTexts["太和二年闰三月（828）"].exists)
        shot("v281-exam-result", app)
        let person = app.buttons["explore_t_liufen_tang"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "刘蕡")
        shot("v281-liufen-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["两次应试各是哪一科"], in: app)
        shot("v281-liufen-reading", app)
    }

    @MainActor func testV281HenghaiReassignmentShowsSeparateAppointments() {
        let app = openSearchEvent("李同捷获授兖海", id: "v281_reroute")
        XCTAssertTrue(app.staticTexts["太和元年五月（827）"].exists)
        shot("v281-henghai-event", app)
        let reading = app.buttons["eventObject_v281_obj_henghai"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["横海、兖海与沧景之争"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "九月才奏报拔城")).firstMatch, in: app)
        shot("v281-henghai-reading", app)
    }

    @MainActor func testV281WaterwheelLinksToFarmBookReading() {
        let app = openSearchEvent("给郑白渠沿线百姓", id: "v281_waterwheel")
        XCTAssertTrue(app.staticTexts["太和二年闰三月（828）"].exists)
        let reading = app.buttons["eventObject_v281_obj_fields"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["太和二年的农书与郑白渠水车"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "《兆人本业》三卷")).firstMatch, in: app)
        shot("v281-fields-reading", app)
    }

    @MainActor func testV280YangzhouCanalOpensProposalAndSource() {
        let app = openSearchEvent("王播奏开扬州新河", id: "v280_canal")
        let reading = app.buttons["eventObject_v280_obj_canal"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["王播奏开扬州漕河"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "规划长度为十九里")).firstMatch, in: app)
        shot("v280-canal-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let chronicle = app.buttons["source_v279_jing"]
        reach(chronicle, in: app)
        XCTAssertLessThan(chronicle.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v280-canal-sources", app)
    }

    @MainActor func testV280YangzhouPoemsDistinguishGiftAndReply() {
        let app = openSearchEvent("在扬州席上赠诗", id: "v280_yangzhou")
        let reading = app.buttons["eventObject_v280_obj_poems"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["扬州席上白居易与刘禹锡唱和"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不能仅凭一题认定")).firstMatch, in: app)
        shot("v280-yangzhou-reading", app)
    }

    @MainActor func testV280WenzongHandoffShowsAccessionAndTitulature() {
        let app = openSearchEvent("江王李涵受册即位", id: "v280_wen_ascends")
        XCTAssertTrue(app.staticTexts["宝历二年十二月（826—827）"].exists)
        shot("v280-wenzong-event", app)
        let reading = app.buttons["eventObject_v280_obj_handoff"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["宝历末宫中之变与文宗受册"].waitForExistence(timeout: 8))
        reach(app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "三宫称谓怎样变化")).firstMatch, in: app)
        shot("v280-wenzong-reading", app)
    }

    @MainActor func testV280ZhaoyiInterimAssignmentLinksToBiography() {
        let app = openSearchEvent("刘从谏先获留后", id: "v280_liu_interim")
        let person = app.buttons["explore_t_liucongjian"]
        app.swipeUp()
        reach(person, in: app)
        XCTAssertLessThan(person.frame.maxY, app.tabBars.firstMatch.frame.minY)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "刘从谏")
        shot("v280-zhaoyi-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["昭义主帅去世为什么要先核发丧"], in: app)
        shot("v280-zhaoyi-reading", app)
    }

    @MainActor private func openSearchEvent(_ query: String, id: String) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText(query)
        let result = app.buttons["search_event_" + id]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        return app
    }

    @MainActor func testV279JingzongAccessionDistinguishesTwoCeremonies() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李湛柩前承统")
        let result = app.buttons["search_event_v279_jing_accession"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["长庆四年正月（824）"].exists)
        shot("v279-accession-event", app)
        let reading = app.buttons["eventObject_v279_obj_accession"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["敬宗受册与两宫尊号"].waitForExistence(timeout: 8))
        let ceremonies = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "丙子宝册礼毕")).firstMatch
        reach(ceremonies, in: app)
        shot("v279-accession-reading", app)
    }

    @MainActor func testV279JingzongMotherLinksToWangReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("尊生母王氏为皇太后")
        let result = app.buttons["search_event_v279_mother_dowager"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v279-dowager-event", app)

        let mother = app.buttons["explore_t_wang_gongxi"]
        app.swipeUp()
        reach(mother, in: app)
        XCTAssertLessThan(mother.frame.maxY, app.tabBars.firstMatch.frame.minY)
        mother.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "王氏")
        shot("v279-wang-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["早年如何进入太子宫"], in: app)
        shot("v279-wang-reading", app)
    }

    @MainActor func testV279OfficeDisputeSeparatesAppointments() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("韩愈和李绅官职")
        let result = app.buttons["search_event_v279_two_transfers"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let reading = app.buttons["eventObject_v279_obj_office"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["韩愈与李绅的台参与职事争论"].waitForExistence(timeout: 8))
        let later = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "翌年端州之贬另有所指")).firstMatch
        reach(later, in: app)
        shot("v279-office-reading", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let biography = app.buttons["source_v279_shen"]
        reach(biography, in: app)
        XCTAssertLessThan(biography.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v279-office-sources", app)
    }

    @MainActor func testV279PalaceMaterialsLeadsToLaborReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("木石改供山陵")
        let result = app.buttons["search_event_v279_timber"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v279-timber-event", app)
        let reading = app.buttons["eventObject_v279_obj_materials"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["别殿木石、山陵和地方役工"].waitForExistence(timeout: 8))
        let labor = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "难以通行的山地也需要人力")).firstMatch
        reach(labor, in: app)
        shot("v279-timber-reading", app)
    }

    @MainActor func testV278ShenzhouAppointmentAndSiegeReadSeparately() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("深州尚未解围")
        let result = app.buttons["search_event_v278_wt_granted"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["长庆二年二月（822）"].exists)
        shot("v278-shenzhou-event", app)
        let reading = app.buttons["eventObject_v278_obj_grain"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["深州援军的粮道与魏博租赋"].waitForExistence(timeout: 8))
        let tax = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "动用本镇六州租赋")).firstMatch
        reach(tax, in: app)
        shot("v278-shenzhou-grain", app)
    }

    @MainActor func testV278SaltProposalRetainsRuralExchange() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("官售盐法")
        let result = app.buttons["search_event_v278_salt_rejected"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v278-salt-event", app)
        let reading = app.buttons["eventObject_v278_obj_salt"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["韩愈《论变盐法事宜状》"].waitForExistence(timeout: 8))
        let terms = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "先取盐以后偿付")).firstMatch
        reach(terms, in: app)
        shot("v278-salt-reading", app)
    }

    @MainActor func testV278HangzhouRouteAndWaterRecordHaveDifferentDates() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("出为杭州刺史")
        let result = app.buttons["search_event_v278_bai_hangzhou"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["长庆二年七月（822）"].exists)
        shot("v278-hangzhou-event", app)

        let reading = app.buttons["eventObject_v278_obj_lake"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["白居易《钱塘湖石记》"].waitForExistence(timeout: 8))
        let date = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "长庆四年三月")).firstMatch
        reach(date, in: app)
        shot("v278-hangzhou-water", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let preface = app.buttons["source_v278_hangzhou"]
        reach(preface, in: app)
        XCTAssertLessThan(preface.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v278-hangzhou-sources", app)
    }

    @MainActor func testV278BianzhouDecisionLeadsToLiFengji() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李逢吉主张另命帅")
        let result = app.buttons["search_event_v278_bian_discussion"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let official = app.buttons["explore_t_lifengji"]
        app.swipeUp()
        reach(official, in: app)
        XCTAssertLessThan(official.frame.maxY, app.tabBars.firstMatch.frame.minY)
        official.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李逢吉")
        shot("v278-li-fengji-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["裴度、元稹罢相后如何任官"], in: app)
        shot("v278-li-fengji-reading", app)
    }

    @MainActor func testV277MuzongSequenceLeadsToEarlyReignReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let sequence = app.tabBars.buttons["帝序"]
        XCTAssertTrue(sequence.waitForExistence(timeout: 10))
        sequence.tap()
        let reign = app.buttons["succession_t_15"]
        reachReadingLink(reign, in: app)
        reign.tap()
        let hero = app.buttons["personHero"]
        XCTAssertTrue(hero.waitForExistence(timeout: 8))
        hero.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李恒")
        shot("v277-muzong-profile", app)
        openArticle(in: app)
        reach(app.staticTexts["即位次年才改元"], in: app, attempts: 16)
        shot("v277-muzong-reading", app)
    }

    @MainActor func testV277SuccessionKeepsCauseOfDeathUncertain() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("死因记载有异")
        let result = app.buttons["search_event_v277_xian_dies"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和十五年正月（820）"].exists)
        shot("v277-succession-event", app)
        let reading = app.buttons["eventObject_v277_obj_court"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["宪宗暴崩和穆宗即位的史籍记载"].waitForExistence(timeout: 8))
        let differing = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "具体致死经过仍难")).firstMatch
        reach(differing, in: app)
        shot("v277-succession-reading", app)
    }

    @MainActor func testV277ChengdeChangesLeadToComparativeReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("王承元移任义成")
        let result = app.buttons["search_event_v277_wang_transfer"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v277-transfer-event", app)
        let reading = app.buttons["eventObject_v277_obj_hebei"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["成德与卢龙的接任安排"].waitForExistence(timeout: 8))
        let provisioning = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "原州军府财用留在镇州")).firstMatch
        reach(provisioning, in: app)
        shot("v277-transfer-reading", app)
    }

    @MainActor func testV277ChangqingTreatyDistinguishesThreeDates() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("在长安城西盟誓")
        let result = app.buttons["search_event_v277_tibet_pledge"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["长庆元年十月（821）"].exists)
        let reading = app.buttons["eventObject_v277_obj_treaty"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["长庆唐蕃会盟与会盟碑"].waitForExistence(timeout: 8))
        let dates = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "823年碑文纪年")).firstMatch
        reach(dates, in: app)
        shot("v277-treaty-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let monument = app.buttons["source_v277_inscription"]
        reach(monument, in: app)
        XCTAssertLessThan(monument.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v277-treaty-sources", app)
    }

    @MainActor func testV276ZiqingDivisionAndAppointment() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("淄青十二州分为三道")
        let result = app.buttons["search_event_v276_ziqing_three"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v276-division-event", app)

        let topic = app.buttons["eventObject_v276_obj_split"]
        reach(topic, in: app)
        XCTAssertLessThan(topic.frame.midY, app.tabBars.firstMatch.frame.minY)
        topic.tap()
        XCTAssertTrue(app.staticTexts["杨于陵分置淄青三道"].waitForExistence(timeout: 8))
        let jurisdictions = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "淄、青、齐、登、莱为一道")).firstMatch
        reach(jurisdictions, in: app)
        shot("v276-division-reading", app)
    }

    @MainActor func testV276InquestReviewRetainsUncertainty() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("供词与郓州赏簿有出入")
        let result = app.buttons["search_event_v276_inquest_review"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和十四年七月（819）"].exists)
        shot("v276-inquest-event", app)
        let linked = app.buttons["eventObject_v274_obj_inquest"]
        reach(linked, in: app)
        XCTAssertLessThan(linked.frame.midY, app.tabBars.firstMatch.frame.minY)
        linked.tap()
        XCTAssertTrue(app.staticTexts["武元衡遇害案的初审、东都线索与复讯"].waitForExistence(timeout: 8))

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let laterSource = app.buttons["source_v276_b"]
        reach(laterSource, in: app)
        XCTAssertLessThan(laterSource.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v276-inquest-sources", app)
    }

    @MainActor func testV276TaxPetitionLinksToLiBoReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("把逃户租税摊给邻户")
        let result = app.buttons["search_event_v276_tax_appeal"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v276-tax-event", app)

        let official = app.buttons["explore_t_libo_yuanhe"]
        app.swipeUp()
        reach(official, in: app)
        XCTAssertLessThan(official.frame.maxY, app.tabBars.firstMatch.frame.minY)
        official.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李渤")
        shot("v276-li-bo", app)
        openArticle(in: app)
        reach(app.staticTexts["由读书进入朝廷任事"], in: app)
        shot("v276-li-bo-reading", app)
    }

    @MainActor func testV276FamenLinksRelicTextAndArchaeology() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("迎请法门寺佛骨")
        let result = app.buttons["search_event_v276_famen"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let archaeology = app.buttons["eventObject_v60_obj_famen"]
        reach(archaeology, in: app)
        shot("v276-famen-event", app)
        let essay = app.buttons["eventObject_v276_obj_relic"]
        reach(essay, in: app)
        essay.tap()
        XCTAssertTrue(app.staticTexts["韩愈《论佛骨表》与元和迎请"].waitForExistence(timeout: 8))
        shot("v276-famen-reading", app)
    }

    @MainActor func testV275HuaixiReliefDistinguishesRecipients() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("淮西百姓给复二年")
        let result = app.buttons["search_event_v275_civil_relief"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和十二年十月（817）"].exists)
        shot("v275-relief-event", app)

        let reading = app.buttons["eventObject_v275_obj_relief"]
        reach(reading, in: app)
        XCTAssertLessThan(reading.frame.midY, app.tabBars.firstMatch.frame.minY)
        reading.tap()
        XCTAssertTrue(app.staticTexts["蔡州战后的给复与衣粮"].waitForExistence(timeout: 8))
        let recipients = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "给其家衣粮五年")).firstMatch
        reach(recipients, in: app)
        shot("v275-relief-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v275_chron"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v275-relief-sources", app)
    }

    @MainActor func testV275CaiSettlementLinksToMaZong() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("马总先入蔡州")
        let result = app.buttons["search_event_v275_ma_first"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v275-ma-commission", app)

        let official = app.buttons["explore_t_mazong"]
        app.swipeUp()
        reach(official, in: app)
        XCTAssertLessThan(official.frame.maxY, app.tabBars.firstMatch.frame.minY)
        official.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "马总")
        shot("v275-ma-person", app)

        openArticle(in: app)
        reach(app.staticTexts["从州县官到刑部侍郎"], in: app)
        shot("v275-ma-reading", app)
    }

    @MainActor func testV275SteleReadingExplainsRewriting() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("吴元济随后被擒")
        let result = app.buttons["search_event_v275_cai_take"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v275-cai-event", app)
        let reading = app.buttons["eventObject_v275_obj_stele"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["韩愈《平淮西碑》与段文昌重撰"].waitForExistence(timeout: 8))
        let rewritten = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "令段文昌重撰勒石")).firstMatch
        reach(rewritten, in: app)
        shot("v275-stele-reading", app)
    }

    @MainActor func testV274HuaixiGrainRouteFromTransferDepot() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("河阴转运院遇袭")
        let result = app.buttons["search_event_v274_heyin"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v274-heyin-event", app)
        let reading = app.buttons["eventObject_v274_obj_heyin"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["河阴转运院与江淮粮运"].waitForExistence(timeout: 8))
        let storage = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "河阴院存什么")).firstMatch
        reach(storage, in: app)
        shot("v274-heyin-reading", app)
    }

    @MainActor func testV274LuoyangInvestigationLinksToLuYuanyingReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("查得李师道相关线索")
        let result = app.buttons["search_event_v274_luoyang_inquiry"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v274-luoyang-event", app)
        let inquest = app.buttons["eventObject_v274_obj_inquest"]
        reach(inquest, in: app)
        XCTAssertTrue(inquest.exists)
        let official = app.buttons["explore_t_lvyuanying"]
        app.swipeUp()
        reach(official, in: app)
        XCTAssertLessThan(official.frame.maxY, app.tabBars.firstMatch.frame.minY)
        official.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "吕元膺")
        shot("v274-lu-yuanying", app)
        openArticle(in: app)
        reach(app.staticTexts["地方办案与朝中封驳"], in: app)
        shot("v274-lu-yuanying-reading", app)
    }

    @MainActor func testV274PipaReadingDistinguishesPrefaceAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("在江州作")
        let result = app.buttons["search_event_v274_pipa"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和十一年秋（816）"].exists)
        let reading = app.buttons["eventObject_v274_obj_pipa"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["白居易《琵琶行》并序"].waitForExistence(timeout: 8))
        let opening = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "先读序里的两年")).firstMatch
        reach(opening, in: app)
        shot("v274-pipa-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let original = app.buttons["source_v274_pipa"]
        reach(original, in: app)
        XCTAssertLessThan(original.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v274-pipa-sources", app)
    }

    @MainActor func testV274LiuAppointmentsLinkToLiteraryContext() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let globalSearch = app.buttons["globalSearch"]
        XCTAssertTrue(globalSearch.waitForExistence(timeout: 10))
        globalSearch.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("先授播州又改连州")
        let result = app.buttons["search_event_v274_liu_prefecture"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v274-liu-appointments", app)
        let reading = app.buttons["eventObject_v274_obj_plant"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["柳宗元《种树郭橐驼传》"].waitForExistence(timeout: 8))

        let note = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "不等同于创作年月")).firstMatch
        reach(note, in: app)
        XCTAssertLessThan(note.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v274-liu-literary-context", app)
    }

    @MainActor func testV273WeiBoRewardsAndHouseholdRelief() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("六州居民给复")
        let result = app.buttons["search_event_v273_wei_reward"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和七年十一月（812）"].exists)
        shot("v273-weibo-reward", app)

        let reading = app.buttons["eventObject_v273_obj_wei_arrangement"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["魏博六州的版籍、官员与犒赏"].waitForExistence(timeout: 8))
        let distinction = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "前者犒军")).firstMatch
        reach(distinction, in: app)
        shot("v273-weibo-reading", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v273_b"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v273-weibo-sources", app)
    }

    @MainActor func testV273HuaixiSuccessionLinksToWuYuanji() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("吴元济隐匿丧讯")
        let result = app.buttons["search_event_v273_wuyang_dies"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和九年九月（814）"].exists)
        shot("v273-huaixi-succession", app)

        let successor = app.buttons["explore_t_wuyuanji"]
        reach(successor, in: app)
        successor.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "吴元济")
        shot("v273-wu-yuanji", app)

        openArticle(in: app)
        reach(app.staticTexts["父亲在世时任过哪些官"], in: app)
        shot("v273-wu-yuanji-article", app)
    }

    @MainActor func testV273GeographicTreatiseExplainsMissingMaps() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李吉甫编成")
        let result = app.buttons["search_event_v273_geography"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let reading = app.buttons["eventObject_v273_obj_geography"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["李吉甫《元和郡县图志》"].waitForExistence(timeout: 8))
        let passage = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "原配地图也已不存")).firstMatch
        reach(passage, in: app)
        shot("v273-geography-transmission", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v273_geo"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v273-geography-sources", app)
    }

    @MainActor func testV272TaxValuationDistinguishesMoneyAndGoods() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("按省估折纳")
        let result = app.buttons["search_event_v272_three_taxes"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和三年九月以后（808）"].exists)
        shot("v272-tax-event", app)

        let reading = app.buttons["eventObject_v272_obj_tax_valuation"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["裴垍议送使、留州与省估"].waitForExistence(timeout: 8))
        let example = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "二百五十文就须四匹")).firstMatch
        reach(example, in: app)
        shot("v272-tax-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v271_t237"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v272-tax-sources", app)
    }

    @MainActor func testV272DirectCounselExamLinksToNiuSengruReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("牛僧孺等应直言")
        let result = app.buttons["search_event_v272_exam_808"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和三年四月（808）"].exists)
        shot("v272-exam-event", app)

        let memorial = app.buttons["eventObject_v272_obj_exam_808"]
        reach(memorial, in: app)
        XCTAssertTrue(memorial.exists)
        let examinee = app.buttons["explore_t_niusengru"]
        reach(examinee, in: app)
        examinee.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "牛僧孺")
        shot("v272-niu-person", app)

        openArticle(in: app)
        let chapter = app.staticTexts["做县尉时又赴制举"]
        reach(chapter, in: app)
        shot("v272-niu-article", app)
    }

    @MainActor func testV272ChengdeSettlementLinksToAntiwarMemorial() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("复王承宗成德")
        let result = app.buttons["search_event_v272_wang_restored"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和五年七月（810）"].exists)
        shot("v272-chengde-event", app)

        let reading = app.buttons["eventObject_v272_obj_stop_campaign"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["白居易《请罢兵第二状》"].waitForExistence(timeout: 8))
        shot("v272-chengde-reading", app)
    }

    @MainActor func testV271FiscalSurveyShowsCoverageAndSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("汇报户口")
        let result = app.buttons["search_event_v271_census_807"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和二年（807）"].exists)
        shot("v271-census-event", app)

        let reading = app.buttons["eventObject_v271_obj_census"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["李吉甫《元和国计簿》"].waitForExistence(timeout: 8))
        let scope = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "十五道七十一州")).firstMatch
        reach(scope, in: app)
        shot("v271-census-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v271_t237"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v271-census-sources", app)
    }

    @MainActor func testV271LutouPassLinksToGaoChongwenBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("鹿头关西粮路")
        let result = app.buttons["search_event_v271_lutou_supplies"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和元年九月（806）"].exists)
        shot("v271-lutou-event", app)

        let reading = app.buttons["eventObject_v271_obj_lutou"]
        reach(reading, in: app)
        XCTAssertTrue(reading.exists)
        let general = app.buttons["explore_t_gaochongwen"]
        reach(general, in: app)
        general.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "高崇文")
        shot("v271-gao-person", app)

        openArticle(in: app)
        let chapter = app.staticTexts["从长武军府的备粮练兵起步"]
        reach(chapter, in: app)
        shot("v271-gao-article", app)
    }

    @MainActor func testV271SpecialExamConnectsToWheatHarvestPoem() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("元和初策试制举")
        let result = app.buttons["search_event_v271_exam_806"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["元和元年四月（806）"].exists)
        shot("v271-exam-event", app)

        let policies = app.buttons["eventObject_v271_obj_special_exam"]
        reach(policies, in: app)
        XCTAssertTrue(policies.exists)
        let poem = app.buttons["eventObject_v271_obj_wheat"]
        reach(poem, in: app)
        poem.tap()
        XCTAssertTrue(app.staticTexts["白居易《观刈麦》"].waitForExistence(timeout: 8))
        shot("v271-wheat-reading", app)
    }

    @MainActor func testV270ShunzongReadingLinksIllnessAndSuccession() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let button = app.buttons["globalSearch"]
        XCTAssertTrue(button.waitForExistence(timeout: 10))
        button.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李诵")
        let result = app.buttons["search_person_t_shunzong"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        openArticle(in: app)
        let chapter = app.staticTexts["从储位到病中即位"]
        reach(chapter, in: app)
        shot("v270-shun-reading", app)

        let contents = app.buttons["articleContents"]
        XCTAssertTrue(contents.isHittable)
        contents.tap()
        XCTAssertTrue(app.buttons["储位长期受到宫廷事务牵动"].waitForExistence(timeout: 5))
        let retirement = app.buttons["退居兴庆宫以后"]
        XCTAssertTrue(retirement.exists)
        retirement.tap()
        XCTAssertTrue(app.staticTexts["退居兴庆宫以后"].waitForExistence(timeout: 5))
        shot("v270-shun-retirement", app)
    }

    @MainActor func testV270DroughtMemorialDistinguishesDelayAndRemission() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let button = app.buttons["globalSearch"]
        XCTAssertTrue(button.waitForExistence(timeout: 10))
        button.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("韩愈奏请缓征")
        let result = app.buttons["search_event_v270_hanyu_petition"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元十九年冬（803—804）"].exists)
        shot("v270-drought-event", app)

        let reading = app.buttons["eventObject_v270_obj_drought"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["韩愈《御史台上论天旱人饥状》"].waitForExistence(timeout: 8))
        let passage = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "延期与免除的差别")).firstMatch
        reach(passage, in: app)
        shot("v270-drought-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v270_drought"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v270-drought-sources", app)
    }

    @MainActor func testV270SuccessionKeepsEraAndEdictDatesSeparate() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let button = app.buttons["globalSearch"]
        XCTAssertTrue(button.waitForExistence(timeout: 10))
        button.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("太上皇诰改贞元")
        let result = app.buttons["search_event_v270_era_change"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["永贞元年八月5日（805）"].exists)
        shot("v270-era-change", app)

        let reading = app.buttons["eventObject_v270_obj_succession"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["805年的遗诏、监国制与传位诰"].waitForExistence(timeout: 8))
        let passage = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "储君身份与受命听政")).firstMatch
        reach(passage, in: app)
        shot("v270-succession-reading", app)
    }

    @MainActor func testV270LiuYuxiExileLinksToEarlierAdministrativeCareer() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let button = app.buttons["globalSearch"]
        XCTAssertTrue(button.waitForExistence(timeout: 10))
        button.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("刘禹锡再贬朗州")
        let result = app.buttons["search_event_v270_liu_second_exile"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["永贞元年十一月（805）"].exists)
        shot("v270-liu-exile", app)

        let official = app.buttons["explore_t_liuyuxi"]
        reach(official, in: app)
        official.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "刘禹锡")
        shot("v270-liu-person", app)

        openArticle(in: app)
        let chapter = app.staticTexts["从科举进杜佑幕府"]
        reach(chapter, in: app)
        shot("v270-liu-article", app)
    }

    @MainActor func testV269PyuMusicLinksToInstrumentsAndWorldHeritage() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("骠国使团经南诏")
        let result = app.buttons["search_event_v269_pyu_arrival"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元十八年正月（802）"].exists)
        shot("v269-pyu-event", app)

        let instruments = app.buttons["eventObject_v269_obj_pyu_music"]
        reach(instruments, in: app)
        XCTAssertTrue(instruments.exists)
        let cities = app.buttons["eventObject_v269_obj_pyu_cities"]
        reach(cities, in: app)
        cities.tap()
        XCTAssertTrue(app.staticTexts["骠国古城遗址群"].waitForExistence(timeout: 8))
        shot("v269-pyu-cities", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v269_unesco"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v269-pyu-sources", app)
    }

    @MainActor func testV269XuzhouEnvoyLinksToBiographicalReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李鄘赴徐州宣慰")
        let result = app.buttons["search_event_v269_xuzhou_envoy"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元十六年夏（800）"].exists)
        shot("v269-xuzhou-event", app)

        let reading = app.buttons["eventObject_v269_obj_xuzhou_letter"]
        reach(reading, in: app)
        XCTAssertTrue(reading.exists)
        let envoy = app.buttons["explore_t_liyong_ambassador"]
        reach(envoy, in: app)
        envoy.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李鄘")
        shot("v269-liyong-person", app)

        openArticle(in: app)
        let chapter = app.staticTexts["早年从朔方幕府入官"]
        reach(chapter, in: app)
        shot("v269-liyong-article", app)
    }

    @MainActor func testV269HuaixiAppointmentPreservesDisputedMonth() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("韩全义任招讨使")
        let result = app.buttons["search_event_v269_han_command"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元十六年二月（800）"].exists)
        let note = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "系任命于正月")).firstMatch
        reach(note, in: app)
        shot("v269-huaixi-date", app)
    }

    @MainActor func testV268PalaceMarketLinksToLiteratureAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("宫市采购交回")
        let result = app.buttons["search_event_v268_wu_market"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元十四年八月（798）"].exists)
        shot("v268-market-event", app)

        let reading = app.buttons["eventObject_v268_obj_market"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["《卖炭翁》与长安宫市"].waitForExistence(timeout: 8))
        shot("v268-market-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v268_coal"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v268-market-sources", app)
    }

    @MainActor func testV268FangquWaterKeepsBothHistoricalAccounts() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("方渠筑城求水")
        let result = app.buttons["search_event_v268_fangqu_water"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元十三年二月至三月（797）"].exists)
        shot("v268-fangqu-event", app)

        let reading = app.buttons["eventObject_v268_obj_fangqu_well"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["方渠故井与边地筑城"].waitForExistence(timeout: 8))
        let passage = app.staticTexts.matching(NSPredicate(format: "label CONTAINS %@", "青蛇引出泉水")).firstMatch
        reach(passage, in: app)
        shot("v268-fangqu-reading", app)
    }

    @MainActor func testV268MilitaryHandoverLinksToDongJinBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("董晋轻装赴任")
        let result = app.buttons["search_event_v268_dong_arrives"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元十二年七月（796）"].exists)
        shot("v268-dong-event", app)

        let report = app.buttons["eventObject_v268_obj_dong_report"]
        reach(report, in: app)
        XCTAssertTrue(report.exists)
        let official = app.buttons["explore_t_dongjin"]
        reach(official, in: app)
        official.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "董晋")
        shot("v268-dong-person", app)

        openArticle(in: app)
        let chapter = app.staticTexts["明经出身，曾随使团去回纥"]
        reach(chapter, in: app)
        shot("v268-dong-article", app)
    }

    @MainActor func testV267DiancangAccordLinksToDocumentsAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("点苍山盟誓")
        let result = app.buttons["search_event_v267_diancang"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元十年正月（794）"].exists)
        shot("v267-diancang-event", app)

        let reading = app.buttons["eventObject_v267_obj_diancang_oath"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["一份盟书怎样在神祠、水域、祖庙与朝廷之间分存"].waitForExistence(timeout: 8))
        shot("v267-diancang-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v267_nanzhao"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v267-diancang-sources", app)
    }

    @MainActor func testV267TeaTaxLinksToPolicyAndZhangPangBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("张滂奏征茶税")
        let result = app.buttons["search_event_v60t_e02"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元九年正月（793）"].exists)
        shot("v267-tea-event", app)

        let reading = app.buttons["eventObject_v267_obj_tea_revenue"]
        reach(reading, in: app)
        XCTAssertTrue(reading.exists)
        let official = app.buttons["explore_t_zhangpang"]
        reach(official, in: app)
        official.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "张滂")
        shot("v267-zhangpang-person", app)

        openArticle(in: app)
        let chapter = app.staticTexts["盐铁职掌怎样从度支分出"]
        reach(chapter, in: app)
        shot("v267-zhangpang-article", app)
    }

    @MainActor func testV267LocalGrainAndTransportShowLinkedReadings() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("西北沿边加价籴粮")
        let result = app.buttons["search_event_v267_local_grain"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元八年九月（792）"].exists)

        let comparison = app.buttons["eventObject_v266_obj_he_di"]
        reach(comparison, in: app)
        XCTAssertTrue(comparison.exists)
        let reading = app.buttons["eventObject_v267_obj_frontier_grain"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["水灾推高江淮米价，为什么还要远运进关中"].waitForExistence(timeout: 8))
        shot("v267-grain-reading", app)
    }

    @MainActor func testV266GrainPurchasesKeepLunarAndCivilDates() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("赵光奇陈说负担")
        let result = app.buttons["search_event_v266_grain_purchase"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元三年十二月1日（788）"].exists)
        shot("v266-hedi-event", app)

        let reading = app.buttons["eventObject_v266_obj_he_di"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["为什么丰收以后，一户人家仍说日子难过"].waitForExistence(timeout: 8))
        shot("v266-hedi-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v266_t233"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v266-hedi-sources", app)
    }

    @MainActor func testV266ZhongheFestivalDistinguishesDecreeAndHoliday() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("定二月初一为中和节")
        let result = app.buttons["search_event_v266_zhonghe"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元五年正月（789）"].exists)
        shot("v266-zhonghe-event", app)

        let reading = app.buttons["eventObject_v266_obj_zhonghe"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["春日放假、馈赠刀尺、献种与祈年"].waitForExistence(timeout: 8))
        shot("v266-zhonghe-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v266_festival"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v266-zhonghe-sources", app)
    }

    @MainActor func testV266XiananMarriageLinksToPrincessAndFather() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("准咸安公主婚事")
        let result = app.buttons["search_event_v266_heqin_approved"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元三年九月（787）"].exists)
        let princess = app.buttons["explore_t_xianan_princess"]
        reach(princess, in: app)
        princess.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "咸安公主")
        shot("v266-xianan-person", app)

        let relationships = app.buttons["category_relationships"]
        reach(relationships, in: app)
        relationships.tap()
        let father = app.buttons["parent_t_dezong"]
        XCTAssertTrue(father.waitForExistence(timeout: 8))
        XCTAssertTrue(father.label.contains("李适"))
        shot("v266-xianan-family", app)
    }

    @MainActor func testV265PingliangAccordsKeepIntercalaryDateAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("平凉会盟遇袭")
        let result = app.buttons["search_event_v60t_m06"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元三年闰五月（787）"].exists)
        shot("v265-pingliang-event", app)

        let reading = app.buttons["eventObject_v265_obj_pingliang"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["从议定地点和礼节读787年的平凉遇袭"].waitForExistence(timeout: 8))
        shot("v265-pingliang-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v265_pingliang"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v265-pingliang-sources", app)
    }

    @MainActor func testV265SanmenRoadLinksToGrainTransportReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("开凿十八里车道")
        let result = app.buttons["search_event_v265_sanmen"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["贞元二年二月（786）"].exists)
        shot("v265-sanmen-event", app)

        let reading = app.buttons["eventObject_v265_obj_sanmen_road"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["漕船遇到峡谷险段，粮食怎样换车再上船"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["建筑与纪念"].exists)
        shot("v265-sanmen-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v265_libi"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v265-sanmen-sources", app)
    }

    @MainActor func testV265LuoYuanguangFindsLiYuanliangReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("骆元光")
        let result = app.buttons["search_person_t_liyuanliang"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李元谅")
        shot("v265-li-yuanliang", app)

        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["骆元光与李元谅的关中经历"].exists)
        shot("v265-li-yuanliang-reader", app)
    }

    @MainActor func testV264XingyuanAmnestyLinksToProclamationAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("在奉天改元赦天下")
        let result = app.buttons["search_event_v43t_xingyuan"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["兴元元年正月1日（784）"].exists)
        shot("v264-amnesty-event", app)

        let reading = app.buttons["eventObject_v264_obj_amnesty"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["一份诏令怎样停战、罢税和争取军镇"].waitForExistence(timeout: 8))
        shot("v264-amnesty-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let original = app.buttons["source_v264_amnesty"]
        reach(original, in: app)
        XCTAssertLessThan(original.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v264-amnesty-sources", app)
    }

    @MainActor func testV264RecoveryOfChanganLinksToLiShengAndDispatch() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李晟等收复长安")
        let result = app.buttons["search_event_v264_recover"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["兴元元年五月28日（784）"].exists)
        shot("v264-recover-event", app)

        let dispatch = app.buttons["eventObject_v264_obj_dispatch"]
        reach(dispatch, in: app)
        XCTAssertTrue(dispatch.isHittable)

        let person = app.buttons["explore_t_lisheng"]
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李晟")
        shot("v264-li-sheng", app)

        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["李晟从东渭桥到收复长安"].exists)
        shot("v264-li-sheng-reader", app)
    }

    @MainActor func testV263EmergencyLeviesDisplayReadingAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("朝廷开征间架税")
        let result = app.buttons["search_event_v263_taxes"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["建中四年六月5日（783）"].exists)
        shot("v263-levies-event", app)

        let reading = app.buttons["eventObject_v263_obj_levies"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["屋子怎样计税，买卖怎样扣钱"].waitForExistence(timeout: 8))
        shot("v263-levies-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let chronicle = app.buttons["source_v263_t228"]
        reach(chronicle, in: app)
        XCTAssertLessThan(chronicle.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v263-levies-sources", app)
    }

    @MainActor func testV263FengtianDefenceLinksToHunJianLongRead() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("浑瑊到奉天")
        let result = app.buttons["search_event_v263_feng_guard"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["建中四年十月5至13日（783）"].exists)
        shot("v263-fengtian-event", app)

        let person = app.buttons["explore_t_hunjian"]
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "浑瑊")
        shot("v263-hun-jian", app)

        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["浑瑊怎样接手奉天防务"].exists)
        shot("v263-hun-jian-reader", app)
    }

    @MainActor func testV262TwoTaxEventLinksToReformAndMemorial() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("两税法推行")
        let result = app.buttons["search_event_v43t_two_tax"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["建中元年二月（780）"].exists)
        shot("v262-two-tax-event", app)

        let reform = app.buttons["eventObject_v262_obj_two_tax"]
        reach(reform, in: app)
        XCTAssertTrue(app.buttons["eventObject_v262_obj_luzhi"].exists)
        reform.tap()
        XCTAssertTrue(app.staticTexts["从报户口、核田亩到夏秋两次输纳"].waitForExistence(timeout: 8))
        shot("v262-two-tax-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let memorial = app.buttons["source_v262_luzhi"]
        reach(memorial, in: app)
        XCTAssertLessThan(memorial.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v262-two-tax-sources", app)
    }

    @MainActor func testV262ChengdeSuccessionLinksToLiWeiyueLongRead() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李惟岳请袭成德")
        let result = app.buttons["search_event_v262_chengde_succession"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["建中二年正月（781）"].exists)
        shot("v262-chengde-event", app)

        let person = app.buttons["explore_t_liweiyue"]
        reach(person, in: app)
        person.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "李惟岳")
        shot("v262-li-weiyue", app)

        openArticle(in: app)
        XCTAssertTrue(app.staticTexts["李惟岳与成德军府的分裂"].exists)
        shot("v262-li-weiyue-reader", app)
    }

    @MainActor func testV261BaiquWaterUseLinksToCanalGazetteer() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("白渠支流拆")
        let event = app.buttons["search_event_v261_baiqu"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["大历十三年正月（778）"].exists)
        shot("v261-baiqu-event", app)

        let reading = app.buttons["eventObject_v261_obj_baiqu"]
        reach(reading, in: app)
        reading.tap()
        XCTAssertTrue(app.staticTexts["用同一条水渠灌田、磨粮，如何分配用水"].waitForExistence(timeout: 8))
        shot("v261-baiqu-reading", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let gazetteer = app.buttons["source_v261_canal"]
        reach(gazetteer, in: app)
        XCTAssertLessThan(gazetteer.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v261-baiqu-sources", app)
    }

    @MainActor func testV261DezongAccessionHasSeparateRecordedDate() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李适即位")
        let event = app.buttons["search_event_v261_accession"]
        reach(event, in: app)
        event.tap()
        XCTAssertTrue(app.staticTexts["大历十四年五月23日（779）"].exists)
        shot("v261-dezong-accession", app)

        let ruler = app.buttons["explore_t_dezong"]
        reach(ruler, in: app)
        ruler.tap()
        let hero = app.buttons["personHero"]
        XCTAssertTrue(hero.waitForExistence(timeout: 8))
        XCTAssertTrue(hero.label.contains("李适"))
        hero.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "李适")
        shot("v261-dezong-person", app)
    }

    @MainActor func testV261YanStelePresentsMuseumAndResearchDates() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("颜勤礼碑")
        let stele = app.buttons["search_object_v60_obj_yanqinli"]
        XCTAssertTrue(stele.waitForExistence(timeout: 10))
        stele.tap()
        let dating = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@ AND label CONTAINS %@", "779年", "766年")).firstMatch
        XCTAssertTrue(dating.waitForExistence(timeout: 8))
        shot("v261-yan-dates", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let research = app.buttons["source_v261_yan_dating"]
        reach(research, in: app)
        XCTAssertLessThan(research.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v261-yan-sources", app)
    }

    @MainActor func testV260YongpingMemorialLinksFromEventToBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("令狐彰临终封籍")
        let event = app.buttons["search_event_v260_estate_sealed"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["大历八年二月（773）"].exists)
        shot("v260-yongping-event", app)

        let memorial = app.buttons["eventObject_v260_obj_yongping_memorial"]
        reach(memorial, in: app)
        memorial.tap()
        XCTAssertTrue(app.staticTexts["从仓库、畜牧和属吏读永平军交接"].waitForExistence(timeout: 8))
        shot("v260-yongping-memorial", app)

        let official = app.buttons["explore_t_linghuzhang"]
        reach(official, in: app)
        official.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "令狐彰")
        openArticle(in: app)
        shot("v260-linghu-reading", app)
    }

    @MainActor func testV260BukongRecordsShowManuscriptAndEditedTextSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("不空在长安大兴善寺去世")
        let event = app.buttons["search_event_v260_monk_death"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["大历九年六月（774）"].exists)
        shot("v260-bukong-event", app)

        let records = app.buttons["eventObject_v260_obj_bukong_letters"]
        reach(records, in: app)
        records.tap()
        XCTAssertTrue(app.staticTexts["从奏表与制文读唐代译经和寺院事务"].waitForExistence(timeout: 8))
        shot("v260-bukong-records", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v260_manuscript"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v260-bukong-sources", app)
    }

    @MainActor func testV259WuxiInscriptionShowsCliffAndRubbingSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("刻于祁阳浯溪")
        let event = app.buttons["search_event_v259_wuxi"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["大历六年六月（771）"].exists)
        shot("v259-wuxi-event", app)

        let inscription = app.buttons["eventObject_v259_obj_wuxi"]
        reach(inscription, in: app)
        inscription.tap()
        XCTAssertTrue(app.images["artifactImage"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["从祁阳浯溪原刻读元结与颜真卿"].exists)
        shot("v259-wuxi-cliff", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let rubbing = app.buttons["source_v259_wuxi_rub"]
        reach(rubbing, in: app)
        XCTAssertTrue(rubbing.isHittable)
        let license = app.buttons["source_v259_cc"]
        reach(license, in: app)
        XCTAssertLessThan(license.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v259-wuxi-sources", app)
    }

    @MainActor func testV259FiveOxenShowsPaintingAndLinksHanHuang() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("五牛图")
        let painting = app.buttons["search_object_v259_obj_oxen"]
        reach(painting, in: app)
        painting.tap()
        XCTAssertTrue(app.images["artifactImage"].waitForExistence(timeout: 8))
        shot("v259-oxen-painting", app)

        let painter = app.buttons["explore_t_hanhuang"]
        reach(painter, in: app)
        painter.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "韩滉")
        openArticle(in: app)
        shot("v259-han-reading", app)
    }

    @MainActor func testV258PrincessDiplomaLinksHerBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("崇徽公主受册")
        let event = app.buttons["search_event_v258_princess_envoy"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["大历四年五月至六月（769）"].exists)
        shot("v258-chonghui-envoy", app)

        let diploma = app.buttons["eventObject_v258_obj_diploma"]
        reach(diploma, in: app)
        diploma.tap()
        XCTAssertTrue(app.staticTexts["从册文的称谓读唐与回纥的婚盟"].waitForExistence(timeout: 8))
        shot("v258-chonghui-diploma", app)

        let princess = app.buttons["explore_t_chonghui"]
        reach(princess, in: app)
        princess.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "崇徽公主")
        openArticle(in: app)
        shot("v258-chonghui-reading", app)
    }

    @MainActor func testV258DuFuLateLifeShowsInscriptionAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杜甫晚年旅居湖南")
        let event = app.buttons["search_event_v258_du_last"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["大历五年（770）"].exists)
        shot("v258-dufu-late-life", app)

        let inscription = app.buttons["eventObject_v258_obj_du_cairn"]
        reach(inscription, in: app)
        inscription.tap()
        XCTAssertTrue(app.staticTexts["元稹怎样记杜甫客卒与迁葬"].waitForExistence(timeout: 8))
        shot("v258-dufu-inscription", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let research = app.buttons["source_v258_du_research"]
        reach(research, in: app)
        XCTAssertLessThan(research.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v258-dufu-sources", app)
    }

    @MainActor func testV257WesternSichuanAppointmentLinksCuiNingBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("崔旰正式领西川")
        let event = app.buttons["search_event_v257_two_circuits"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["大历二年七月（767）"].exists)
        shot("v257-two-circuits", app)

        let person = app.buttons["explore_t_cuining"]
        reach(person, in: app)
        person.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "崔宁")
        shot("v257-cui-ning", app)
        openArticle(in: app)
        shot("v257-cui-reading", app)
    }

    @MainActor func testV257KuizhouPoemShowsEditionAndMuseumSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杜甫在夔州写")
        let event = app.buttons["search_event_v257_kuizhou"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["永泰二年秋（766）"].exists)

        let poem = app.buttons["eventObject_v257_obj_qiuxing"]
        reach(poem, in: app)
        poem.tap()
        XCTAssertTrue(app.staticTexts["从白帝城的暮砧读到长安的宫苑"].waitForExistence(timeout: 8))
        shot("v257-qiuxing", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v257_npm"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v257-qiuxing-sources", app)
    }

    @MainActor func testV256ChengduDepartureShowsArchaeologyAndMuseumSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杜甫离开成都")
        let event = app.buttons["search_event_v256_du_journey"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["永泰元年夏秋（765）"].exists)
        shot("v256-departure", app)

        let site = app.buttons["eventObject_v256_obj_cottage"]
        reach(site, in: app)
        site.tap()
        XCTAssertTrue(app.images["artifactImage"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["在成都浣花溪一带看唐代生活遗存"].exists)
        shot("v256-cottage", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v256_museum"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v256-cottage-sources", app)
    }

    @MainActor func testV256BinzhouIncidentLinksDuanAndLaterAccount() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("军士扰民")
        let event = app.buttons["search_event_v256_market"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["广德二年十一月系年（764）"].exists)

        let account = app.buttons["eventObject_v256_obj_duan"]
        reach(account, in: app)
        account.tap()
        XCTAssertTrue(app.staticTexts["柳宗元怎样写军纪、田租与拒收馈赠"].waitForExistence(timeout: 8))
        shot("v256-account", app)

        let person = app.buttons["explore_t_duanxiushi"]
        reach(person, in: app)
        person.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "段秀实")
        openArticle(in: app)
        shot("v256-duanxiushi", app)
    }

    @MainActor func testV255CapitalOccupationConnectsChengYuanzhenToReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("吐蕃军进入长安")
        let event = app.buttons["search_event_v43t_tibet_changan"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["广德元年十月9日（763）"].exists)
        shot("v255-capital", app)

        let official = app.buttons["explore_t_chengyuanzhen"]
        reach(official, in: app)
        official.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "程元振")
        openArticle(in: app)
        shot("v255-chengyuanzhen", app)
    }

    @MainActor func testV255GrainTransportConnectsLetterAndSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("刘晏受命整顿")
        let result = app.buttons["search_event_v43t_grain_transport"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["广德二年三月起（764）"].exists)
        shot("v255-transport", app)

        let letter = app.buttons["eventObject_v255_obj_grain_letter"]
        reach(letter, in: app)
        letter.tap()
        XCTAssertTrue(app.staticTexts["从刘晏给元载的信看京畿粮运如何恢复"].waitForExistence(timeout: 8))
        XCTAssertFalse(app.images["artifactImage"].exists)
        shot("v255-letter", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let biography = app.buttons["source_v43t_jts123"]
        reach(biography, in: app)
        XCTAssertLessThan(biography.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v255-letter-sources", app)
    }

    @MainActor func testV254HebeiDecreeConnectsToChengdeGovernor() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("河北诸州管属")
        let result = app.buttons["search_event_v254_districts"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["宝应二年五月（763）"].exists)
        shot("v254-districts", app)

        let decree = app.buttons["eventObject_v254_obj_hebei"]
        reach(decree, in: app)
        decree.tap()
        XCTAssertTrue(app.staticTexts["从六处分管看763年的战后安排"].waitForExistence(timeout: 8))
        shot("v254-decree", app)

        let governor = app.buttons["explore_t_libaochen"]
        reach(governor, in: app)
        governor.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "李宝臣")
        openArticle(in: app)
        shot("v254-libaochen", app)
    }

    @MainActor func testV254PoemShowsAnImaginedJourneyAndSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("拟想中的归途")
        let event = app.buttons["search_event_v254_dufu"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["763年春"].exists)

        let poem = app.buttons["eventObject_v254_obj_dufu_return"]
        reach(poem, in: app)
        poem.tap()
        XCTAssertTrue(app.staticTexts["从听见捷报到想象一家人的归途"].waitForExistence(timeout: 8))
        XCTAssertFalse(app.images["artifactImage"].exists)
        shot("v254-dufu", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let anthology = app.buttons["source_v254_poem"]
        reach(anthology, in: app)
        XCTAssertLessThan(anthology.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v254-dufu-sources", app)
    }

    @MainActor func testV253PalaceTransitionConnectsZhangToReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("争夺宫门")
        let event = app.buttons["search_event_v253_palace"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["宝应元年四月16日至18日（762）"].exists)
        shot("v253-palace", app)

        let person = app.buttons["explore_t_suzong_zhang"]
        reach(person, in: app)
        person.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "张皇后")
        openArticle(in: app)
        shot("v253-empress-zhang", app)
    }

    @MainActor func testV253YanMoneyShowsBothFacesAndMuseumSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("大钱以一当百")
        let event = app.buttons["search_event_v253_yan_coin"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()

        let coin = app.buttons["eventObject_v253_obj_shuntian"]
        reach(coin, in: app)
        coin.tap()
        XCTAssertTrue(app.images["artifactImage"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["洛阳战时钱币的正反两面"].exists)
        shot("v253-shuntian", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v253_museum"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v253-shuntian-sources", app)
    }

    @MainActor func testV252BattleOfYeConnectsToAnQingxu() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("相州战事失利")
        let battle = app.buttons["search_event_v43t_anye"]
        XCTAssertTrue(battle.waitForExistence(timeout: 10))
        battle.tap()
        XCTAssertTrue(app.staticTexts["乾元二年三月（759）"].exists)
        shot("v252-ye", app)

        let ruler = app.buttons["explore_t_anqingxu"]
        reach(ruler, in: app)
        ruler.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "安庆绪")
        openArticle(in: app)
        shot("v252-anqingxu", app)
    }

    @MainActor func testV252PoemConnectsWartimeHouseholdsToSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("夜间征役")
        let event = app.buttons["search_event_v252_shihao"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["乾元二年春（759）"].exists)

        let poem = app.buttons["eventObject_v252_obj_shihao"]
        reach(poem, in: app)
        poem.tap()
        XCTAssertTrue(app.staticTexts["从一户人家的夜晚读相州败后的征役"].waitForExistence(timeout: 8))
        XCTAssertFalse(app.images["artifactImage"].exists)
        shot("v252-poem", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let anthology = app.buttons["source_v252_shihao"]
        reach(anthology, in: app)
        XCTAssertLessThan(anthology.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v252-poem-sources", app)
    }

    @MainActor func testV251MintingConnectsCoinPhotoAndDiwuQi() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("初以一当十")
        let event = app.buttons["search_event_v251_copper"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["乾元元年七月（758）"].exists)
        shot("v251-minting", app)

        let coin = app.buttons["eventObject_v251_obj_qianyuan"]
        reach(coin, in: app)
        coin.tap()
        XCTAssertTrue(app.images["artifactImage"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["从758年新钱看唐廷如何筹措军费"].exists)
        shot("v251-coin", app)

        let official = app.buttons["explore_t_diwuqi"]
        reach(official, in: app)
        official.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "第五琦")
        openArticle(in: app)
        shot("v251-diwuqi", app)
    }

    @MainActor func testV251TribunalShowsLunarBoundaryAndHistoricalSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("按六等处置")
        let event = app.buttons["search_event_v251_tribunal"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["至德二载十二月（758）"].exists)
        shot("v251-tribunal", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let biography = app.buttons["source_v251_xian"]
        reach(biography, in: app)
        XCTAssertLessThan(biography.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v251-tribunal-sources", app)
    }

    @MainActor func testV250SuiyangFallConnectsLaterAfterwordToXuYuan() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("睢阳失陷")
        let event = app.buttons["search_event_v250_fall"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["至德二载十月9日（757）"].exists)
        shot("v250-suiyang", app)

        let afterword = app.buttons["eventObject_v250_obj_suiyang"]
        reach(afterword, in: app)
        afterword.tap()
        XCTAssertTrue(app.staticTexts["韩愈于807年追记睢阳，并为许远作辨"].waitForExistence(timeout: 5))
        shot("v250-afterword", app)
        let commander = app.buttons["explore_t_xuyuan"]
        reach(commander, in: app)
        commander.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "许远")
        openArticle(in: app)
        shot("v250-xuyuan", app)
    }

    @MainActor func testV250BeizhengDisplaysLeapMonthAndEditionSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("凤翔北行探家")
        let event = app.buttons["search_event_v250_journey"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["至德二载闰八月（757）"].exists)
        let poem = app.buttons["eventObject_v250_obj_beizheng"]
        reach(poem, in: app)
        poem.tap()
        let verse = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "闰八月初吉")).firstMatch
        XCTAssertTrue(verse.waitForExistence(timeout: 5))
        shot("v250-beizheng", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let edition = app.buttons["source_v250_bei_edition"]
        reach(edition, in: app)
        XCTAssertLessThan(edition.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v250-beizheng-sources", app)
    }

    @MainActor func testV249SearchKeepsCrossYearLunarOrder() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("756")
        let expected = ["v247_retreat", "v247_fall", "v248_jiashan"].map { "search_event_" + $0 }
        XCTAssertTrue(app.buttons[expected[0]].waitForExistence(timeout: 10))
        let actual = app.buttons.allElementsBoundByIndex.map(\.identifier)
        XCTAssertEqual(actual.filter { expected.contains($0) }, expected)
        shot("v249-lunar-order", app)
    }

    @MainActor func testV249ChangAnEventConnectsSpringPoemAndAuthor() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("陷落的长安")
        let event = app.buttons["search_event_v249_spring"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["至德二载三月（757）"].exists)
        shot("v249-changan", app)

        let poem = app.buttons["eventObject_v43t_chunwang"]
        reach(poem, in: app)
        poem.tap()
        let verse = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "烽火连三月，家书抵万金")).firstMatch
        XCTAssertTrue(verse.waitForExistence(timeout: 5))
        shot("v249-spring-poem", app)
        let author = app.buttons["explore_t_dufu"]
        reach(author, in: app)
        author.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "杜甫")
        openArticle(in: app)
        shot("v249-dufu", app)
    }

    @MainActor func testV248ShuRouteLinksPaintingWithDatingEvidence() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("玄宗经散关入蜀")
        let event = app.buttons["search_event_v248_west"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["天宝十五载六月—至德元载七月（756）"].exists)
        shot("v248-shu-route", app)

        let painting = app.buttons["eventObject_v248_obj_shu"]
        reach(painting, in: app)
        painting.tap()
        XCTAssertTrue(app.images["artifactImage"].waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["绢本青绿山水中的玄宗入蜀故事"].exists)
        shot("v248-painting", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v248_shu"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v248-painting-sources", app)
    }

    @MainActor func testV248ShuofangInventoryLeadsToDuHongjianReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("朔方造册")
        let event = app.buttons["search_event_v248_stocks"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        shot("v248-stock-report", app)

        let official = app.buttons["explore_t_duhongjian"]
        reach(official, in: app)
        official.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "杜鸿渐")
        openArticle(in: app)
        shot("v248-duhongjian", app)
    }

    @MainActor func testV247ChangshanLinksLaterDraftAndOfficial() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("常山粮尽")
        let event = app.buttons["search_event_v247_fall"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["天宝十五载正月（756）"].exists)
        shot("v247-changshan", app)

        let draft = app.buttons["eventObject_v247_obj_ji_zhi"]
        reach(draft, in: app)
        draft.tap()
        XCTAssertTrue(app.staticTexts["祭侄文稿"].firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["颜真卿于758年起草，追悼常山事变中罹难的颜季明"].exists)
        let image = app.images["artifactImage"]
        XCTAssertTrue(image.exists)
        XCTAssertLessThan(image.frame.height, 200)
        shot("v247-draft", app)

        let official = app.buttons["explore_t_yangaoqing"]
        reach(official, in: app)
        official.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "颜杲卿")
        openArticle(in: app)
        XCTAssertTrue(app.buttons["articleContents"].waitForExistence(timeout: 8))
        shot("v247-yangaoqing", app)
    }

    @MainActor func testV247TongguanWithdrawalShowsSourcesAboveTabs() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()

        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("退保潼关")
        let event = app.buttons["search_event_v247_retreat"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts["天宝十四载十二月（756）"].exists)
        shot("v247-tongguan", app)

        let sourceList = app.buttons["资料与出处"]
        reach(sourceList, in: app)
        sourceList.tap()
        let history = app.buttons["source_v245_gao"]
        reach(history, in: app)
        XCTAssertLessThan(history.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v247-tongguan-sources", app)
    }

    @MainActor func testV246NanzhaoBattleLinksLaterInscriptionAndRuler() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("仲通兵败西洱河")
        let result = app.buttons["search_event_v246_first_nanzhao"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["天宝十载四月（751）"].exists)
        shot("v246-nanzhao-battle", app)

        let artifact = app.buttons["eventObject_v246_obj_dehua"]
        reach(artifact, in: app)
        artifact.tap()
        XCTAssertTrue(app.staticTexts["南诏德化碑"].firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts["766年太和城所立，回述天宝年间的战事"].exists)
        shot("v246-dehua-stele", app)
        let ruler = app.buttons["explore_t_geluofeng"]
        reach(ruler, in: app)
        ruler.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "阁罗凤")
        shot("v246-geluofeng", app)
    }

    @MainActor func testV246HorseFodderLedgerShowsExcavationEvidence() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("驿馆马料账")
        let result = app.buttons["search_event_v246_horses"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let artifact = app.buttons["eventObject_v246_obj_horse"]
        reach(artifact, in: app)
        artifact.tap()
        XCTAssertTrue(app.staticTexts["交河郡长行坊支贮马料文卷"].firstMatch.waitForExistence(timeout: 5))
        shot("v246-horse-ledger", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let study = app.buttons["source_v246_horse"]
        reach(study, in: app)
        XCTAssertLessThan(study.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v246-horse-source", app)
    }

    @MainActor func testV245WeiJianCaseLinksHuangfuBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("皇甫惟明受审")
        let result = app.buttons["search_event_v245_arrest"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["天宝五载正月（746）"].exists)
        shot("v245-weijian-case", app)

        let envoy = app.buttons["explore_t_huangfuweiming"]
        reach(envoy, in: app)
        envoy.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["被贬以后另有追命"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "天宝六载正月"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v245-huangfu-reading", app)
    }

    @MainActor func testV245HuaqingRenamingLinksBathArchaeology() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("改称华清宫")
        let result = app.buttons["search_event_v245_huaqing"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["天宝六载十月（747）"].exists)
        let artifact = app.buttons["eventObject_v245_obj_huaqing"]
        reach(artifact, in: app)
        artifact.tap()
        XCTAssertTrue(app.staticTexts["唐华清宫汤池遗址"].firstMatch.waitForExistence(timeout: 5))
        shot("v245-huaqing-site", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let gazetteer = app.buttons["source_v245_huaqing"]
        reach(gazetteer, in: app)
        XCTAssertLessThan(gazetteer.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v245-huaqing-sources", app)
    }

    @MainActor func testV244TaiheChronologyLinksArchaeologyAndRuler() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("迁居太和城")
        let result = app.buttons["search_event_v244_taihe"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "另有741年说"
        )).firstMatch.exists)
        shot("v244-taihe-move", app)

        let artifact = app.buttons["eventObject_v244_obj_taihe"]
        reach(artifact, in: app)
        artifact.tap()
        XCTAssertTrue(app.staticTexts["南诏太和城遗址"].firstMatch.waitForExistence(timeout: 5))
        shot("v244-taihe-site", app)
        let ruler = app.buttons["explore_t_piluoge"]
        reach(ruler, in: app)
        ruler.tap()
        XCTAssertTrue(app.staticTexts["personName"].waitForExistence(timeout: 8))
        XCTAssertEqual(app.staticTexts["personName"].label, "皮逻阁")
        shot("v244-piluoge", app)
    }

    @MainActor func testV244CensusLinksNanpingFragmentsAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("全国户、口和乡县")
        let result = app.buttons["search_event_v244_census"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["天宝元年（742）"].exists)
        shot("v244-census", app)
        let artifact = app.buttons["eventObject_v244_obj_nanping"]
        reach(artifact, in: app)
        artifact.tap()
        XCTAssertTrue(app.staticTexts["开元二十九年西州天山县南平乡籍"].firstMatch.waitForExistence(timeout: 5))
        shot("v244-nanping", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let primaryStudy = app.buttons["source_v244_register"]
        reach(primaryStudy, in: app)
        XCTAssertLessThan(primaryStudy.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v244-nanping-sources", app)
    }

    @MainActor func testV243ThreePrincesCaseLinksLiYingReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("太子李瑛")
        let result = app.buttons["search_event_v243_three"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["开元二十五年四月（737）"].exists)
        shot("v243-three-princes", app)
        let heir = app.buttons["explore_t_li_ying"]
        reach(heir, in: app)
        heir.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["三位皇子的母亲各是谁"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "皇甫德仪"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v243-li-ying-maternal-lines", app)
    }

    @MainActor func testV243JinglingBurialLinksStoneCoffinAndMuseum() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("葬于敬陵")
        let result = app.buttons["search_event_v243_burial"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["开元二十六年二月（738）"].exists)
        let artifact = app.buttons["eventObject_v243_obj_jingling"]
        reach(artifact, in: app)
        artifact.tap()
        XCTAssertTrue(app.staticTexts["武惠妃敬陵石椁"].firstMatch.waitForExistence(timeout: 5))
        shot("v243-jingling-artifact", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v243_coffin"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v243-jingling-museum", app)
    }

    @MainActor func testV242GrainWarehouseArtifactOpensEmperorOverview() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("河阴与三门")
        let result = app.buttons["search_event_v242_warehouses"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v242-warehouses", app)

        let artifact = app.buttons["eventObject_v242_obj_hanjia"]
        reach(artifact, in: app)
        artifact.tap()
        XCTAssertTrue(app.staticTexts["含嘉仓铭砖拓片"].firstMatch.waitForExistence(timeout: 5))
        shot("v242-hanjia", app)
        let emperor = app.buttons["explore_t_xuanzong"]
        reach(emperor, in: app)
        XCTAssertFalse(emperor.staticTexts["家族"].exists)
        shot("v242-artifact-person-links", app)
        emperor.tap()
        let name = app.staticTexts["personName"]
        XCTAssertTrue(name.waitForExistence(timeout: 8))
        XCTAssertEqual(name.label, "李隆基")
        XCTAssertTrue(app.navigationBars["人物概览"].exists)
        shot("v242-emperor-overview", app)
    }

    @MainActor func testV242ChilingBoundaryLeadsToJinchengReading() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李佺奉使")
        let result = app.buttons["search_event_v242_boundary"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["开元二十二年（734）"].exists)
        shot("v242-chiling-boundary", app)
        let princess = app.buttons["explore_t_jincheng_princess"]
        reach(princess, in: app)
        princess.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["赤岭从互市地点成为议界地点"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "733年金城公主再请在此立碑"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v242-jincheng-chiling", app)
    }

    @MainActor func testV241CalendarLinksDatedMilestonesAndPrimarySource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("颁于有司")
        let result = app.buttons["search_event_v241_publish"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["开元十七年（729）"].exists)
        shot("v241-calendar-publish", app)

        let object = app.buttons["eventObject_v241_obj_dayan"]
        reach(object, in: app)
        object.tap()
        XCTAssertTrue(app.staticTexts["《开元大衍历》"].firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "728年奏进"
        )).firstMatch.exists)
        shot("v241-calendar-object", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let source = app.buttons["source_v241_calendar"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v241-calendar-sources", app)
    }

    @MainActor func testV241GuazhouRecoveryLinksZhangShouguiAndArchaeology() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("召集流散居民")
        let result = app.buttons["search_event_v241_restore"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v241-guazhou-recovery", app)
        let person = app.buttons["explore_t_zhangshougui"]
        reach(person, in: app)
        XCTAssertTrue(person.exists)
        let object = app.buttons["eventObject_v241_obj_suoyang"]
        reach(object, in: app)
        object.tap()
        XCTAssertTrue(app.staticTexts["锁阳城遗址与古渠系"].firstMatch.waitForExistence(timeout: 5))
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "塔尔寺遗址"
        )).firstMatch.exists)
        shot("v241-suoyang-object", app)
    }

    @MainActor func testV240HouseholdRegisterLinksYuwenRongBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("检括逃移人户")
        let result = app.buttons["search_event_v240_register"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v240-register", app)

        let inspector = app.buttons["explore_t_yuwenrong"]
        reach(inspector, in: app)
        inspector.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["地方申报为什么值得怀疑"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "把已经登记的人户算作客户"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v240-yuwen-rong", app)
    }

    @MainActor func testV240PujinBridgeLinksArchaeologyAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("蒲津桥在开元")
        let result = app.buttons["search_event_v240_bridge"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let object = app.buttons["eventObject_v240_obj_pujin"]
        reach(object, in: app)
        object.tap()
        XCTAssertTrue(app.staticTexts["蒲津渡铁牛与浮桥锚碇"].firstMatch.waitForExistence(timeout: 5))
        shot("v240-pujin-object", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        reach(app.buttons["source_v240_iron"], in: app)
        let source = app.buttons["source_v240_road"]
        reach(source, in: app)
        XCTAssertLessThan(source.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v240-pujin-sources", app)
    }

    @MainActor func testV239CurrencyRestrictionLinksSuTingBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("江淮查括恶钱")
        let result = app.buttons["search_event_v239_currency_end"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v239-currency-restrictions", app)

        let minister = app.buttons["explore_t_suting"]
        reach(minister, in: app)
        minister.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["钱禁到江淮之后"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "萧隐之在江淮的做法引起怨言"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v239-su-ting", app)
    }

    @MainActor func testV239EasternCapitalBooksLinkCatalogAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("马怀素请校官书")
        let result = app.buttons["search_event_v239_eastbooks"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let catalogue = app.buttons["eventObject_v239_obj_sibu"]
        reach(catalogue, in: app)
        catalogue.tap()
        XCTAssertTrue(app.staticTexts["《群书四部录》"].firstMatch.waitForExistence(timeout: 5))
        shot("v239-book-catalogue", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        reach(app.buttons["source_v239_biblio"], in: app)
        let annals = app.buttons["source_v43t_jts8"]
        reach(annals, in: app)
        XCTAssertLessThan(annals.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v239-catalogue-sources", app)
    }

    @MainActor func testV238LocustDecisionLinksLuHuaishenBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("督州县捕蝗")
        let result = app.buttons["search_event_v238_locust"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v238-locust-decision", app)

        let minister = app.buttons["explore_t_luhuaishen"]
        reach(minister, in: app)
        minister.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["治蝗为何有不同意见"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "卢怀慎担心大量捕杀会伤和气"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v238-lu-huaishen", app)
    }

    @MainActor func testV238JianfuTranslationLinksPagodaAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("荐福寺设译场")
        let result = app.buttons["search_event_v238_translation"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let tower = app.buttons["eventObject_v238_obj_jianfu_pagoda"]
        reach(tower, in: app)
        tower.tap()
        XCTAssertTrue(app.staticTexts["小雁塔"].firstMatch.waitForExistence(timeout: 5))
        shot("v238-small-pagoda", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        reach(app.buttons["source_v238_pagoda"], in: app)
        let records = app.buttons["source_v238_monk"]
        reach(records, in: app)
        XCTAssertLessThan(records.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v238-pagoda-sources", app)
    }

    @MainActor func testV237RuizongRestorationLinksLiuYouqiuBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("睿宗再即帝位")
        let result = app.buttons["search_event_v237_restore"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["唐隆元年六月24日（710）"].exists)
        shot("v237-ruizong-restoration", app)

        let adviser = app.buttons["explore_t_liuyouqiu"]
        reach(adviser, in: app)
        adviser.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["少帝让位前的劝进"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "李重茂暂仍在位"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v237-liu-youqiu", app)
    }

    @MainActor func testV237JingyunBellLinksObjectAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("景龙观铸景云钟")
        let result = app.buttons["search_event_v237_bell"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let bell = app.buttons["eventObject_v237_obj_jingyun_bell"]
        reach(bell, in: app)
        bell.tap()
        XCTAssertTrue(app.staticTexts["景云钟"].firstMatch.waitForExistence(timeout: 5))
        shot("v237-jingyun-bell", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        reach(app.buttons["source_v237_bell"], in: app)
        let records = app.buttons["source_v237_dao"]
        reach(records, in: app)
        XCTAssertLessThan(records.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v237-jingyun-sources", app)
    }

    @MainActor func testV236JinchengBetrothalLinksPrincessBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("许婚吐蕃赞普")
        let result = app.buttons["search_event_v236_betrothal"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v236-jincheng-betrothal", app)

        let princess = app.buttons["explore_t_jincheng_princess"]
        reach(princess, in: app)
        princess.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["中宗送到始平县"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "李显亲自送金城公主至始平"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v236-jincheng-shipping", app)
    }

    @MainActor func testV236QianlingReburialLinksGateTowersAndMuseum() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("改葬乾陵")
        let result = app.buttons["search_event_v236_reburial"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let towers = app.buttons["eventObject_v236_obj_gate_towers"]
        reach(towers, in: app)
        towers.tap()
        XCTAssertTrue(app.staticTexts["懿德太子墓阙楼图（之二）"].firstMatch.waitForExistence(timeout: 5))
        shot("v236-gate-towers", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        reach(app.buttons["source_v236_wall"], in: app)
        let annals = app.buttons["source_v236_sons"]
        reach(annals, in: app)
        XCTAssertLessThan(annals.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v236-gate-towers-sources", app)
    }

    @MainActor func testV235ShenlongLinksZhangJianzhiBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("发动神龙政变")
        let result = app.buttons["search_event_v43t_shenlong"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v235-shenlong", app)

        let person = app.buttons["explore_t_zhangjianzhi"]
        reach(person, in: app)
        person.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["李显即位与二月复唐"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "二月还有恢复唐国号"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v235-jianzhi", app)
    }

    @MainActor func testV235GoushanLinksRubbingAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("谒升仙太子庙")
        let result = app.buttons["search_event_v235_goushan"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let rubbing = app.buttons["eventObject_v235_obj_shengxian"]
        reach(rubbing, in: app)
        rubbing.tap()
        XCTAssertTrue(app.staticTexts["升仙太子庙碑拓本"].firstMatch.waitForExistence(timeout: 5))
        shot("v235-shengxian", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        reach(app.buttons["source_v235_stele"], in: app)
        let comparison = app.buttons["source_v234_song"]
        reach(comparison, in: app)
        XCTAssertLessThan(comparison.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v235-shengxian-sources", app)
    }

    @MainActor func testV234YingzhouLinksSunWanrongBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("孙万荣攻陷营州")
        let result = app.buttons["search_event_v234_yingzhou"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        shot("v234-yingzhou", app)

        let person = app.buttons["explore_t_sunwanrong"]
        reach(person, in: app)
        person.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["李尽忠死后领众"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "李尽忠在696年秋季去世"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v234-sun-wanrong", app)
    }

    @MainActor func testV234SongshanRiteLinksProtectedSite() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("武则天封嵩岳")
        let result = app.buttons["search_event_v234_songshan"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let site = app.buttons["eventObject_v234_obj_songshan_altar"]
        reach(site, in: app)
        site.tap()
        XCTAssertTrue(app.staticTexts["登封大周封祀坛遗址"].firstMatch.waitForExistence(timeout: 5))
        shot("v234-songshan-altar", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        reach(app.buttons["source_v234_altar"], in: app)
        let museum = app.buttons["source_v234_song"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v234-songshan-sources", app)
    }

    @MainActor func testV233DiCaseLinksContemporaryBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("狄仁杰等被控谋反")
        let result = app.buttons["search_event_v233_di_case"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["狄仁杰等被控谋反，复核后免死"].firstMatch.waitForExistence(timeout: 5))
        shot("v233-di-case", app)
        let official = app.buttons["explore_t_laijunchen"]
        reach(official, in: app)
        official.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["狄仁杰等案牵涉多人"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "重新查问后"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v233-lai-biography", app)
    }

    @MainActor func testV233FourGarrisonsLinkYutianManuscript() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("复取安西四镇")
        let result = app.buttons["search_event_v43t_four_garrisons"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let manuscript = app.buttons["eventObject_v233_obj_yutian_record"]
        reach(manuscript, in: app)
        manuscript.tap()
        XCTAssertTrue(app.staticTexts["于阗汉文文书《事目历》"].firstMatch.waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从人物继续探索"].exists)
        shot("v233-yutian-manuscript", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let catalog = app.buttons["source_v233_record"]
        reach(catalog, in: app)
        let frontier = app.buttons["source_v233_western"]
        reach(frontier, in: app)
        XCTAssertLessThan(frontier.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v233-yutian-sources", app)
    }

    @MainActor func testV232BozhouLinksTangPrinceWithSameName() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李冲在博州起兵")
        let result = app.buttons["search_event_v232_bozhou"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["琅邪王李冲在博州起兵"].firstMatch.waitForExistence(timeout: 5))
        shot("v232-bozhou", app)

        let prince = app.buttons["explore_t_lichong_langye"]
        reach(prince, in: app)
        prince.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["两位李冲应按朝代辨认"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "唐代李冲是琅邪王"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v232-langye-biography", app)
    }

    @MainActor func testV232MingtangCompletionLinksArchaeologySources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("洛阳明堂建成")
        let result = app.buttons["search_event_v232_mingtang"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let object = app.buttons["eventObject_v232_obj_mingtang"]
        reach(object, in: app)
        object.tap()
        XCTAssertTrue(app.staticTexts["洛阳宫城明堂遗址"].firstMatch.waitForExistence(timeout: 5))
        shot("v232-mingtang", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let archaeology = app.buttons["source_v232_hall"]
        reach(archaeology, in: app)
        let annals = app.buttons["source_v43t_jts6"]
        reach(annals, in: app)
        XCTAssertLessThan(annals.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v232-mingtang-sources", app)
    }

    @MainActor func testV231RegencyDisputeLinksPeiYanBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("裴炎请太后归政")
        let result = app.buttons["search_event_v231_pei_death"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["裴炎请太后归政，随后被处死"].firstMatch.waitForExistence(timeout: 5))
        shot("v231-pei-case", app)

        let minister = app.buttons["explore_t_peiyan"]
        reach(minister, in: app)
        minister.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["在扬州起兵后请求归政"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "建议太后还政"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v231-pei-biography", app)
    }

    @MainActor func testV231ImperialBurialLinksSteleAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("高宗入葬乾陵")
        let result = app.buttons["search_event_v231_qianling"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let object = app.buttons["eventObject_v231_obj_shusheng_stele"]
        reach(object, in: app)
        object.tap()
        XCTAssertTrue(app.staticTexts["乾陵述圣纪碑"].firstMatch.waitForExistence(timeout: 5))
        shot("v231-qianling-stele", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let steleSource = app.buttons["source_v231_stele"]
        reach(steleSource, in: app)
        let annals = app.buttons["source_v43t_jts5"]
        reach(annals, in: app)
        XCTAssertLessThan(annals.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v231-qianling-sources", app)
    }

    @MainActor func testV230NewCrownPrinceLinksZhanghuaiBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("雍王李贤受立")
        let result = app.buttons["search_event_v230_xian_heir"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["雍王李贤受立为皇太子"].firstMatch.waitForExistence(timeout: 5))
        shot("v230-xian-heir", app)

        let prince = app.buttons["explore_t_li_xian_zhanghuai"]
        reach(prince, in: app)
        prince.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["675年六月受立"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "两人都未正式即皇帝位"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v230-zhanghuai-biography", app)
    }

    @MainActor func testV230LongmenCompletionLinksInscriptionSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("大卢舍那像龛毕功")
        let result = app.buttons["search_event_v230_finish_cave"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()

        let object = app.buttons["eventObject_v230_obj_lushena"]
        reach(object, in: app)
        object.tap()
        XCTAssertTrue(app.staticTexts["龙门石窟大卢舍那像龛"].firstMatch.waitForExistence(timeout: 5))
        shot("v230-longmen", app)

        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let inscription = app.buttons["source_v230_cave"]
        reach(inscription, in: app)
        let unesco = app.buttons["source_v53ns_longmen"]
        reach(unesco, in: app)
        XCTAssertLessThan(unesco.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v230-longmen-sources", app)
    }

    @MainActor func testV229WhiteRiverLinksBaekjeRestorationBiography() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("白江口水战")
        let result = app.buttons["search_event_v229_baekgang"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["白江口水战与周留城陷落"].firstMatch.waitForExistence(timeout: 5))
        shot("v229-baekgang", app)

        let prince = app.buttons["explore_t_buyeopung"]
        reach(prince, in: app)
        prince.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["两位百济王子，各有去向"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "扶余隆则曾随义慈王降唐"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v229-buyeopung-biography", app)
    }

    @MainActor func testV229CoinWithdrawalLinksMuseumAndLaterNamesake() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("乾封泉宝停用")
        let result = app.buttons["search_event_v229_withdraw_coin"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts["乾封泉宝停用，原有钱制恢复"].firstMatch.waitForExistence(timeout: 5))

        let object = app.buttons["eventObject_v229_obj_qianfeng"]
        reach(object, in: app)
        object.tap()
        XCTAssertTrue(app.staticTexts["唐乾封泉宝"].firstMatch.waitForExistence(timeout: 5))
        shot("v229-qianfeng-coin", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let original = app.buttons["source_v229_coin"]
        reach(original, in: app)
        let namesake = app.buttons["source_v229_chu_coin"]
        reach(namesake, in: app)
        XCTAssertLessThan(namesake.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v229-qianfeng-sources", app)
    }

    @MainActor func testV228SuccessiveHeirsLinkLiHongWithoutAccession() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("改封李忠为梁王")
        let event = app.buttons["search_event_v228_heir"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "李忠的生母是刘氏，李弘的生母是武皇后"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v228-heir-succession", app)
        let prince = app.buttons["explore_t_lihong"]
        reach(prince, in: app)
        prince.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["身后获追尊，生前未即位"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "李弘生前终为太子"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v228-li-hong-article", app)
    }

    @MainActor func testV228EasternCapitalLinksDingdingGateSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("洛阳宫改号东都")
        let event = app.buttons["search_event_v228_eastern"]
        XCTAssertTrue(event.waitForExistence(timeout: 10))
        event.tap()
        let gate = app.buttons["eventObject_v228_obj_dingding"]
        reach(gate, in: app)
        gate.tap()
        XCTAssertTrue(app.staticTexts["洛阳定鼎门遗址"].firstMatch.waitForExistence(timeout: 5))
        shot("v228-dingding-gate", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let entry = app.buttons["source_v228_dingding"]
        reach(entry, in: app)
        let lastSource = app.buttons["source_v43t_jts4"]
        reach(lastSource, in: app)
        XCTAssertLessThan(lastSource.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v228-dingding-sources", app)
    }

    @MainActor func testV227YonghuiCodeLinksDatedManuscript() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("永徽律疏")
        let publication = app.buttons["search_event_v43t_yonghui_shuyi"]
        XCTAssertTrue(publication.waitForExistence(timeout: 10))
        publication.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "颁新定法制在651年"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v227-yonghui-law-publication", app)
        let law = app.buttons["eventObject_v43t_tanglaw"]
        reach(law, in: app)
        law.tap()
        XCTAssertTrue(app.images["唐律疏议"].firstMatch.waitForExistence(timeout: 5))
        shot("v227-yonghui-manuscript", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let catalogue = app.buttons["source_v227_catalogue"]
        reach(catalogue, in: app)
        XCTAssertLessThan(catalogue.frame.maxY, app.tabBars.firstMatch.frame.minY)
        let lastSource = app.buttons["source_v43t_law_overview"]
        reach(lastSource, in: app)
        XCTAssertLessThan(lastSource.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v227-yonghui-archive-provenance", app)
    }

    @MainActor func testV227FangCaseLinksWuPrinceAndDistinguishesEvidence() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("房遗爱等伏诛")
        let judgment = app.buttons["search_event_v227_executions"]
        XCTAssertTrue(judgment.waitForExistence(timeout: 10))
        judgment.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "对他的实际参与缺独立材料"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v227-fang-case-evidence", app)
        let wuPrince = app.buttons["explore_t_like"]
        reach(wuPrince, in: app)
        wuPrince.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["同母弟的处分另有记录"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "同母弟蜀王李愔被废为庶人"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v227-wu-prince-article", app)
    }

    @MainActor func testV226SearchOrdersZhenguanEventsByRecordedMonth() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("贞观二十年")
        let inspection = app.buttons["search_event_v226_review"]
        XCTAssertTrue(inspection.waitForExistence(timeout: 10))
        let actual = app.buttons.allElementsBoundByIndex.map(\.identifier).filter { $0.hasPrefix("search_event_") }
        let expected = ["v226_review", "v225_trial", "v226_collapse", "v43t_xiyuji", "v226_lingzhou", "v226_delegate"]
            .map { "search_event_" + $0 }
        XCTAssertEqual(actual.filter { expected.contains($0) }, expected)
        shot("v226-recorded-month-order", app)
    }

    @MainActor func testV226TempleAndPagodaHaveSeparateConstructionDates() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("为文德皇后营大慈恩寺")
        let temple = app.buttons["search_event_v226_cien"]
        XCTAssertTrue(temple.waitForExistence(timeout: 10))
        temple.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "慈恩寺塔始建于高宗永徽三年"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v226-temple-event", app)
        let heritage = app.buttons["eventObject_v226_obj_wild_goose_pagoda"]
        reach(heritage, in: app)
        heritage.tap()
        XCTAssertTrue(app.staticTexts["大慈恩寺与大雁塔"].firstMatch.waitForExistence(timeout: 5))
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let unesco = app.buttons["source_v226_unesco"]
        reach(unesco, in: app)
        XCTAssertLessThan(unesco.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v226-pagoda-sources", app)
    }

    @MainActor func testV225AnsiWithdrawalPreservesAnonymousDefender() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("安市未克")
        let result = app.buttons["search_event_v225_withdraw"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "史书失其姓名"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v225-ansi-withdrawal", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let samguk = app.buttons["source_v225_samguk"]
        reach(samguk, in: app)
        XCTAssertLessThan(samguk.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v225-ansi-sources", app)
    }

    @MainActor func testV225TranslationPrefaceLinksSteleAndRubbing() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("译经撰")
        let result = app.buttons["search_event_v225_preface"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "672年"
        )).firstMatch.waitForExistence(timeout: 5))
        let stele = app.buttons["eventObject_v225_obj_shengjiao"]
        reach(stele, in: app)
        stele.tap()
        XCTAssertTrue(app.staticTexts["怀仁集王圣教序碑与拓本"].firstMatch.waitForExistence(timeout: 5))
        shot("v225-shengjiao-object", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let rubbing = app.buttons["source_v225_rubbing"]
        reach(rubbing, in: app)
        XCTAssertLessThan(rubbing.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v225-shengjiao-sources", app)
    }

    @MainActor func testV224WenchengDepartureIncludesTibetanManuscript() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("文成公主入吐蕃")
        let result = app.buttons["search_event_v43t_wencheng"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let painting = app.buttons["eventObject_v60_obj_bunian"]
        reach(painting, in: app)
        shot("v224-wencheng-departure", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let manuscript = app.buttons["source_v224_tib_annals"]
        reach(manuscript, in: app)
        let provenance = app.staticTexts["sourceKind_v224_tib_annals"]
        XCTAssertTrue(provenance.exists)
        XCTAssertTrue(provenance.label.contains("图像与档案"))
        XCTAssertLessThan(manuscript.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v224-wencheng-manuscript-source", app)
    }

    @MainActor func testV224JinPrinceIsAppointedBeforeAccession() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("晋王李治")
        let result = app.buttons["search_event_v224_appoint_zhi"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "立储在643年，即位在649年"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v224-li-zhi-appointed", app)
        let liTai = app.buttons["explore_t_litai"]
        reach(liTai, in: app)
        liTai.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["王府学士如何写出《括地志》"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "今天读到的是残文和后人辑校本"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v224-li-tai-geography-chapter", app)
    }

    @MainActor func testV223ZhaolingFuneralLinksHorseReliefAndSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("葬于昭陵")
        let result = app.buttons["search_event_v223_funeral"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let relief = app.buttons["eventObject_v223_obj_zhaoling_horses"]
        reach(relief, in: app)
        relief.tap()
        XCTAssertTrue(app.images["昭陵六骏"].waitForExistence(timeout: 5))
        shot("v223-zhaoling-relief", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v223_penn"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v223-zhaoling-relief-sources", app)
    }

    @MainActor func testV223HistoriesSeparateBiographiesAndTreatises() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("五部前朝纪传")
        let result = app.buttons["search_event_v223_histories"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let collection = app.buttons["eventObject_v223_obj_five_histories"]
        reach(collection, in: app)
        collection.tap()
        let later = app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "显庆元年（656）才进呈"
        )).firstMatch
        reach(later, in: app)
        shot("v223-histories-and-treatises", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let chronicle = app.buttons["source_v223_huiyao"]
        reach(chronicle, in: app)
        XCTAssertLessThan(chronicle.frame.maxY, app.tabBars.firstMatch.frame.minY)
    }

    @MainActor func testV222JiuchengEventOpensRubbingAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("九成宫醴泉铭")
        let result = app.buttons["search_event_v222_stele"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        let object = app.buttons["eventObject_v222_obj_jiucheng"]
        reach(object, in: app)
        shot("v222-jiucheng-event-links", app)
        object.tap()
        XCTAssertTrue(app.images["《九成宫醴泉铭》拓本"].waitForExistence(timeout: 5))
        shot("v222-jiucheng-rubbing", app)
        let versionNote = app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "清顺治十三年翻刻本"
        )).firstMatch
        reach(versionNote, in: app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v222_npm"]
        reach(museum, in: app)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v222-jiucheng-rubbing-sources", app)
    }

    @MainActor func testV222ChengqianLinksBothParents() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李承乾")
        let result = app.buttons["search_person_t_lichengqian"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        result.tap()
        if !app.buttons["category_relationships"].exists {
            let hero = app.buttons["personHero"]
            reach(hero, in: app)
            hero.tap()
        }
        let relationships = app.buttons["category_relationships"]
        reach(relationships, in: app)
        relationships.tap()
        let father = app.buttons["parent_t_taizong"]
        let mother = app.buttons["parent_t_changsun_empress"]
        XCTAssertTrue(father.waitForExistence(timeout: 5))
        XCTAssertTrue(father.label.contains("父亲"))
        XCTAssertTrue(mother.label.contains("母亲"))
        shot("v222-chengqian-family", app)
    }

    @MainActor func testV221DaiZhouGranaryChapterAndSources() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("戴胄")
        let result = app.buttons["search_person_t_daizhou"]
        XCTAssertTrue(result.waitForExistence(timeout: 5))
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["建议义仓把粮食留在地方"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "是否备足粮食仍取决于收成"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v221-daizhou-granary", app)
        openChapterSources("t_daizhou_v221_5", in: app)
        XCTAssertTrue(app.buttons["source_v221_wang_dai"].waitForExistence(timeout: 5))
        shot("v221-daizhou-granary-sources", app)
    }

    @MainActor func testV221GuanzhongReliefEventAndSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("关内旱饥")
        let result = app.buttons["search_event_v221_relief"]
        XCTAssertTrue(result.waitForExistence(timeout: 5))
        result.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "从御府拿出金帛赎回"
        )).firstMatch.waitForExistence(timeout: 5))
        let sourceButton = app.buttons["资料与出处"]
        reach(sourceButton, in: app)
        sourceButton.tap()
        let chronicle = app.buttons["source_v221_t192"]
        reach(chronicle, in: app)
        XCTAssertLessThan(chronicle.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v221-relief-event-sources", app)
    }

    @MainActor func testV220JianchengChapterDistinguishesCaptureFromCommand() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李建成")
        let result = app.buttons["search_person_t_lijiancheng"]
        XCTAssertTrue(result.waitForExistence(timeout: 5))
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["从释放俘囚到诸葛德威交俘"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "原属其部的诸葛德威在饶阳擒获"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v220-jiancheng-hebei", app)
        openChapterSources("t_lijiancheng_v220_2", in: app)
        XCTAssertTrue(app.buttons["source_v220_t190"].waitForExistence(timeout: 5))
        shot("v220-jiancheng-hebei-source", app)
    }

    @MainActor func testV220JianchengEpitaphSearchAndCatalog() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李建成墓志")
        let result = app.buttons["search_object_v220_obj_jiancheng"]
        XCTAssertTrue(result.waitForExistence(timeout: 5))
        result.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "武德九年六月四日"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v220-jiancheng-epitaph", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let catalog = app.buttons["source_v220_catalog"]
        XCTAssertTrue(catalog.waitForExistence(timeout: 5))
        app.swipeUp()
        XCTAssertTrue(catalog.isHittable)
        XCTAssertLessThan(catalog.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v220-jiancheng-epitaph-source", app)
    }

    @MainActor func testV219LiJingJianglingReliefChapter() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("李靖")
        let result = app.buttons["search_person_t_lijing"]
        XCTAssertTrue(result.waitForExistence(timeout: 5))
        result.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["接收江陵后如何对待家属"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "李孝恭最终没有采用"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v219-li-jing-jiangling", app)
        openChapterSources("t_lijing_v219_3", in: app)
        XCTAssertTrue(app.buttons["source_v219_jing"].waitForExistence(timeout: 5))
        shot("v219-li-jing-jiangling-source", app)
    }

    @MainActor func testV219KaiyuanCoinIsDatedToWude() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "tang"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("开元通宝")
        let result = app.buttons["search_object_v219_obj_kaiyuan"]
        XCTAssertTrue(result.waitForExistence(timeout: 5))
        result.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "武德四年"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v219-kaiyuan-coin", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let museum = app.buttons["source_v219_coin"]
        XCTAssertTrue(museum.waitForExistence(timeout: 5))
        app.swipeUp()
        XCTAssertTrue(museum.isHittable)
        XCTAssertLessThan(museum.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v219-kaiyuan-coin-source", app)
    }

    @MainActor func testV218HuangtaiChapterFollowsTangFounding() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        app.tabBars.buttons["帝序"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "唐朝建立之后，杨侗在东都即位"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v218-sui-succession-introduction", app)
        app.tabBars.buttons["朝代"].tap()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杨侗")
        let emperor = app.buttons["search_person_sui_gongdi_tong"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5))
        emperor.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["皇泰朝廷成立时，唐已在大兴建立"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "李渊先在大兴即位"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v218-sui-huangtai-succession", app)
        openChapterSources("sui_gongdi_tong_v218_3", in: app)
        XCTAssertTrue(app.buttons["source_v218_t185"].waitForExistence(timeout: 5))
        shot("v218-sui-huangtai-source", app)
    }

    @MainActor func testV218LuokouGranarySearchAndSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("洛口仓")
        let granary = app.buttons["search_object_v218_obj_luokou"]
        XCTAssertTrue(granary.waitForExistence(timeout: 5))
        granary.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "617年翟让、李密"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v218-sui-luokou-granary", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let document = app.buttons["source_v218_store"]
        XCTAssertTrue(document.waitForExistence(timeout: 5))
        app.swipeUp()
        XCTAssertTrue(document.isHittable)
        XCTAssertLessThan(document.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v218-sui-luokou-source", app)
    }

    @MainActor func testV217YangGuangSecondCampaignChapter() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杨广")
        let emperor = app.buttons["search_person_sui_yangdi"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5))
        emperor.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["第二次撤兵的原因，在黎阳和东都"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "杨玄感在黎阳督办粮运"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v217-sui-second-campaign", app)
        openChapterSources("sui_yangdi_v217_3", in: app)
        XCTAssertTrue(app.buttons["source_v217_t182"].waitForExistence(timeout: 5))
        shot("v217-sui-second-campaign-source", app)
    }

    @MainActor func testV217LiyangGranaryArchaeologySource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("黎阳仓")
        let granary = app.buttons["search_object_v217_obj_liyang"]
        reach(granary, in: app)
        granary.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "大伾山北麓"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v217-sui-liyang-granary", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let archaeology = app.buttons["source_v217_arch"]
        XCTAssertTrue(archaeology.waitForExistence(timeout: 5))
        app.swipeUp()
        XCTAssertTrue(archaeology.isHittable)
        XCTAssertLessThan(archaeology.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v217-sui-liyang-granary-source", app)
    }

    @MainActor func testV216CanalChapterDistinguishesWaterways() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杨广")
        let emperor = app.buttons["search_person_sui_yangdi"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5))
        emperor.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["通济渠和邗沟怎样接上"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "山阳到扬子的邗沟"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v216-sui-tongji-and-hangou", app)
        openChapterSources("sui_yangdi_v216_3", in: app)
        XCTAssertTrue(app.buttons["source_v216_t180"].waitForExistence(timeout: 5))
        shot("v216-sui-tongji-and-hangou-source", app)
    }

    @MainActor func testV216GranarySearchAndArchaeologySource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("回洛仓")
        let granary = app.buttons["search_object_v216_obj_huiluo"]
        XCTAssertTrue(granary.waitForExistence(timeout: 5))
        granary.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "大业二年在洛阳城北设回洛仓"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v216-sui-huiluo-granary", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let archaeology = app.buttons["source_v216_store"]
        XCTAssertTrue(archaeology.waitForExistence(timeout: 5))
        app.swipeUp()
        XCTAssertTrue(archaeology.isHittable)
        XCTAssertLessThan(archaeology.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v216-sui-huiluo-granary-source", app)
    }

    @MainActor func testV215MilitaryRegisterAndSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("杨坚")
        let emperor = app.buttons["search_person_sui_wendi"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5))
        emperor.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["军户入州县，军府继续统领"]
        reach(chapter, in: app)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "土地与簿籍照民户办理"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v215-sui-military-register", app)
        openChapterSources("sui_wendi_v215_1", in: app)
        XCTAssertTrue(app.buttons["source_v214_t177"].waitForExistence(timeout: 5))
        shot("v215-sui-military-register-source", app)
    }

    @MainActor func testV215RenshouPalaceArchaeologySource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        let searchButton = app.buttons["globalSearch"]
        XCTAssertTrue(searchButton.waitForExistence(timeout: 10))
        searchButton.tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("仁寿宫")
        let palace = app.buttons["search_object_v215_obj_renshou"]
        XCTAssertTrue(palace.waitForExistence(timeout: 5))
        palace.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "殿基西半部"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v215-renshou-palace", app)
        let sources = app.buttons["资料与出处"]
        reach(sources, in: app)
        sources.tap()
        let archaeology = app.buttons["source_v215_arch"]
        XCTAssertTrue(archaeology.waitForExistence(timeout: 5))
        app.swipeUp()
        XCTAssertTrue(archaeology.isHittable)
        XCTAssertLessThan(archaeology.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v215-renshou-palace-source", app)
    }

    @MainActor func testV214SuiTaxRegisterAndSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        XCTAssertTrue(app.buttons["globalSearch"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("高颎")
        let minister = app.buttons["search_person_sui_gaojiong"]
        XCTAssertTrue(minister.waitForExistence(timeout: 5))
        minister.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["定样究竟要解决什么"]
        XCTAssertTrue(chapter.waitForExistence(timeout: 5))
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "高颎建议颁发统一标准"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v214-sui-tax-register", app)
        openChapterSources("sui_gaojiong_v214_2", in: app)
        XCTAssertTrue(app.buttons["source_v214_food"].waitForExistence(timeout: 5))
        shot("v214-sui-tax-register-source", app)
    }

    @MainActor func testV214SuiCoinMuseumSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "sui"]
        app.launch()
        XCTAssertTrue(app.buttons["globalSearch"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("隋五铢")
        let coin = app.buttons["search_object_v214_obj_sui_wuzhu"]
        XCTAssertTrue(coin.waitForExistence(timeout: 5))
        coin.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "查验外来钱"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v214-sui-wuzhu", app)
        reach(app.buttons["资料与出处"], in: app)
        app.buttons["资料与出处"].tap()
        let museumSource = app.buttons["source_v214_coin_collection"]
        XCTAssertTrue(museumSource.waitForExistence(timeout: 5))
        app.swipeUp()
        XCTAssertTrue(museumSource.isHittable)
        XCTAssertLessThan(museumSource.frame.maxY, app.tabBars.firstMatch.frame.minY)
        shot("v214-sui-wuzhu-source", app)
    }

    @MainActor func testV213ZhouSuccessionDistinguishesBirthFromCourtRank() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.buttons["globalSearch"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("宇文阐")
        let emperor = app.buttons["search_person_ns_zhou_jing"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5))
        emperor.tap()
        openArticle(in: app)
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "生母朱满月"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v213-zhou-jing-birth-mother", app)
        openChapterSources("ns_zhou_jing_v213_1", in: app)
        XCTAssertTrue(app.buttons["source_v213_z9"].waitForExistence(timeout: 5))
        shot("v213-zhou-jing-sources", app)
    }

    @MainActor func testV212YubiDefenderDistinguishesRumorFromHistory() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.buttons["globalSearch"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("韦孝宽")
        let defender = app.buttons["search_person_ns_wei_xiaokuan"]
        XCTAssertTrue(defender.waitForExistence(timeout: 5))
        defender.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["高欢遇伤的传闻为何需要另读"]
        XCTAssertTrue(chapter.waitForExistence(timeout: 5))
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "编年史把它写作讹传"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v212-yubi-defender-reading", app)
        openChapterSources("ns_wei_xiaokuan_v212_3", in: app)
        XCTAssertTrue(app.buttons["source_v212_wei"].waitForExistence(timeout: 5))
        shot("v212-yubi-defender-sources", app)
    }

    @MainActor func testV211EasternWeiRelocationShowsBothCommunities() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.buttons["globalSearch"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("元善见")
        let emperor = app.buttons["search_person_ns_ewei_xiaojing"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5))
        emperor.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["谁要为迁邺让出居处"]
        XCTAssertTrue(chapter.waitForExistence(timeout: 5))
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "部分邺城旧居民又被迁往西面"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v211-ye-relocation-reading", app)
        openChapterSources("ns_ewei_xiaojing_v211_3", in: app)
        let source = app.buttons["source_v211_ws12"]
        XCTAssertTrue(source.waitForExistence(timeout: 5))
        shot("v211-ye-relocation-source", app)
    }

    @MainActor func testV210NorthernWeiReadingLinksLevyToSource() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.buttons["globalSearch"].waitForExistence(timeout: 10))
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5))
        search.tap()
        search.typeText("元诩")
        let emperor = app.buttons["search_person_ns_wei_xiaoming"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5))
        emperor.tap()
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["减调诏能说明多少"]
        XCTAssertTrue(chapter.exists)
        chapter.tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(
            format: "label CONTAINS %@", "避免把承诺直接写成施政成果"
        )).firstMatch.waitForExistence(timeout: 5))
        shot("v210-northern-wei-levy-reading", app)
        openChapterSources("ns_wei_xiaoming_v210_7", in: app)
        let source = app.descendants(matching: .any)["source_v210_ming"]
        reach(source, in: app, attempts: 6)
        XCTAssertTrue(source.exists)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY - 16)
        shot("v210-northern-wei-levy-source", app)
    }

    @MainActor func testV209ChenFallSeparatesPoetryFromStateFailure() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--uitesting", "--ui-dynasty", "northern_southern"]
        app.launch()
        XCTAssertTrue(app.descendants(matching: .any)["dynastyPage"].waitForExistence(timeout: 10))
        app.buttons["dynasty_northern_southern"].tap()
        let overview = app.descendants(matching: .any)["dynastyDetail_northern_southern"]
        XCTAssertTrue(overview.waitForExistence(timeout: 5))
        XCTAssertTrue(overview.staticTexts["朝代总览"].exists)
        XCTAssertFalse(overview.staticTexts["从这里继续"].exists)
        XCTAssertFalse(overview.buttons["dynastySequence_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyFamily_northern_southern"].exists)
        XCTAssertFalse(overview.buttons["dynastyCollection_northern_southern"].exists)
        shot("v209-overview-remains-direct-and-uncluttered", app)

        app.navigationBars.buttons.firstMatch.tap()
        app.buttons["globalSearch"].tap()
        let search = app.searchFields.firstMatch
        XCTAssertTrue(search.waitForExistence(timeout: 5)); search.tap(); search.typeText("陈叔宝")
        let emperor = app.buttons["search_person_ns_chen_houzhu"]
        XCTAssertTrue(emperor.waitForExistence(timeout: 5)); emperor.tap()
        XCTAssertTrue(app.buttons["articleEntry"].waitForExistence(timeout: 5))
        openArticle(in: app)
        app.buttons["articleContents"].tap()
        let chapter = app.buttons["隋的统一优势也需要具体解释"]
        XCTAssertTrue(chapter.exists); chapter.tap()
        let boundary = app.staticTexts.containing(NSPredicate(format: "label CONTAINS %@", "不能用强弱结局倒推必然")).firstMatch
        XCTAssertTrue(boundary.waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["从这里继续"].exists)
        shot("v209-chen-fall-separates-structure-from-moral-blame", app)
        openChapterSources("ns_chen_houzhu_v209_9", in: app)
        let source = app.descendants(matching: .any)["source_v209_zztj176"]
        let upper = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.46))
        let lower = app.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.62))
        for _ in 0..<8 where !source.isHittable {
            if source.exists && source.frame.midY < app.navigationBars.firstMatch.frame.maxY {
                upper.press(forDuration: 0.05, thenDragTo: lower)
            } else {
                lower.press(forDuration: 0.05, thenDragTo: upper)
            }
        }
        XCTAssertTrue(source.isHittable)
        XCTAssertLessThanOrEqual(source.frame.maxY, app.buttons["narrationToggle"].frame.minY - 16)
        shot("v209-chen-fall-source-and-safe-ending", app)
    }

}
