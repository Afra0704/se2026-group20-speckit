# Implementation Plan: 匿名答案講評牆

**Branch**: codex/016-anonymous-discussion | **Date**: 2026-11-29 | **Spec**: [spec.md](spec.md)

## Summary

依016三圖新增每堂講評服務，教師選同題完整有效答案，發布匿名快照，學生由既有state同步並暫停具名結果。

## Technical Context

Python3.13、Flask、SQLite、原生JavaScript；pytest與Node test。不新增依賴。Windows開發／Web瀏覽器。每堂一牆、正常連線5秒同步；不改正式送答、順位、勝組、CSV與Google回填。無待解未知項。

## Constitution Check

使用者2026-11-29回報同學圖意及雙組確認，姓名與獨立紀錄未提供。三圖已CLI渲染。後端檢查原堂／課程授權與CSRF；使用固定結算和活動全文。自動與人工分開記錄，未執行不勾選。設計前後均無憲章衝突。

## Project Structure

- discussion/schema.sql、service.py、routes.py：加法儲存、候選、版本與發布／撤牆。
- db.py、__init__.py：schema和blueprint。
- activities/classroom_routes.py、quiz/results_gateway.py：state投影及最終學生結果閘門。
- static/discussion-wall.js、discussion-teacher.js、discussion.css：匿名渲染／教師選答預覽。
- static/classroom.js、student-room.js及workspace/classroom.html、activities/student_room.html：現有畫面整合。
- tests/integration/test_discussion.py、tests/discussion-wall.test.cjs：功能／權限／同步測試。

## Design and Phases

組件圖Control落在service/routes、Wall落在discussion_states、Projection採明確欄位白名單。類別圖來源只在教師候選，公開快照不存來源組別。時序圖發布BEGIN IMMEDIATE內重新驗權、驗課堂開放且無未結束活動、核對expected_version、驗單題候選並升版；失敗不修改牆。

SQLite trigger在新活動建立／開始及關課的同交易升版撤牆，避免只依賴前端。學生state與牆同讀快照。學生結果最終授權讀取內加講評閘門，教師CSV與結果不變。候選只讀結算，不在讀交易重做結算。

前端沿用generation與AbortController處理資格／切堂，加牆版本拒絕舊資料。學生講評切換清具名結果與選擇，關閉重新讀取歷史。5秒狀態租期清除牆與具名結果，即使fetch掛起仍能撤下；前景先重驗。教師網路未知先讀最新狀態，不自動重送發布。

順序：clarify紀錄→設計→tasks→analyze→測試／實作→回歸→圖對碼→converge。人工教師兩組依quickstart執行，證據未完成不宣稱交付。
