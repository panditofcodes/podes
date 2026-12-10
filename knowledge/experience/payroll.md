# Payroll and Salary Management

## Salary preparation

Reviewed source includes salary preparation records/pages for employee, month, year and company; Pay Slips child records; pay-slip viewing/reporting; pay-slip request/approval records; Salary History; employee salary assignment; Salary Breakdown and Salary Calculation child DocTypes; Other Earnings; Employee Increment Summary; Salary Slip Records; and recurring salary component records with schedule-based creation/update.

## Payroll lifecycle

The existence of an override registration does not establish that salary structures are dynamically selected based on attendance criteria. Do not claim this behavior unless independently verified.
Customizations include Salary Slip form/controller behavior, Salary Structure Assignment override registration, before-save/on-submit hooks, leave-encashment status updates on Salary Slip submission and Attendance particulars used by payroll-related functionality where referenced.

## Attendance-linked payroll

Piyush customized or investigated attendance-based salary calculations, late/early deductions, partial attendance and employee acknowledgment. Related employee settings discussed include `enable_late_acknowledgment` and `enable_extra_late_deduction`; Salary Slip fields include `late_acknowledgment` and `late_acknowledgment_deduction`.

A weighted attendance formula was discussed using categories such as Full Day, Late/Early, Late & Early, 3/4 Day and Half Day. Do not reconstruct omitted formula terms.

## Mid-month salary changes

A scenario involving one salary rate for the first part of a month and another rate for the remaining days was discussed. A general mid-month increment proration engine is not established as completed implementation. Do not claim it as a finished feature.
