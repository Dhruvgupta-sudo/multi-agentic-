# Implementation Plan - Improve ITR & Tax Rules Output Formatting

## Goal Description

The system currently outputs raw JSON (ITR) and stringified JSON (Tax Rules) in the chat window. The goal is to format both into user-friendly cards.

## User Review Required

> [!NOTE]
> This change is purely frontend (React) and CSS. It assumes the backend data formats remain stable.

## Proposed Changes

### Frontend

#### [MODIFY] [App.jsx](file:///c:/c%20drive/training/multi%20agent%20model/frontend/src/App.jsx)

1.  **ITR Card**: (Already Implemented) Displays computed tax return.
2.  **Tax Rules Card** (New):
    - Identify `TAX_RULE_QUERY` responses.
    - Parse the rule string: `Category: <category>\n<json>`.
    - Render a "Rule Card" for each item:
      - **Header**: Rule ID and Description.
      - **Body**: Table/List of applicability, rates, and other params.
      - **Badge**: Category.

#### [MODIFY] [App.css](file:///c:/c%20drive/training/multi%20agent%20model/frontend/src/App.css)

- Add styles for `.tax-rule-card`:
  - Distinct color scheme (e.g., amber/orange border to match the yellow bars in the screenshot).
  - Code-like styling for specific values.

## Verification Plan

### Manual Verification

1.  **ITR Check**: Re-verify "Generate ITR for..." still works.
2.  **Tax Rule Check**:
    - Ask: "What is the tax rate for domestic companies?"
    - Verify that the output is a list of structured cards, NOT raw text.
    - Check that JSON fields like `rule_id`, `description`, `tax_rate` are parsed and shown clearly.
