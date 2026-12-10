# HRMS and Attendance Customization

## Attendance correction

The reviewed source includes an Attendance Correction DocType with employee, shift, date, punch type/time, reason, corrected Attendance reference and status; fiscal-year limits sourced from HR Settings; replacement of an existing submitted Attendance record with corrected data; and employee/approver permission query conditions.

## Shift administration

Shift Variation supports employee selection, creation of a dedicated Shift Type and Shift Assignment processing. Large employee sets can use background processing. Failure details are recorded on the document and in Error Log.

## Check-in processing and reporting

Work includes Attendance Device and Device ID Allotment masters, Backup Checkin Logs, Attendance Logs, device-export processors, normalization, employee matching, duplicate check-in handling, validation, backup and attendance generation. Reports/pages include Employee Attendance Summary, Employee Punching Report, Attendance Approval and Attendance Correction. A Self Attendance document and server method create Attendance from submitted check-in/check-out values.

## Approval-aware check-ins

Employee Checkin approval status values Approved, Pending and Rejected were implemented/discussed. A custom Shift Type override filters retrieved check-ins to Approved while retaining standard HRMS filters. A console test returned a check-in after its status was set to Approved.

## Attendance and payroll concepts

Custom attendance statuses discussed and used in customization work include Full Day, Half Day, Quarter Day, 3/4 Day, Late, Early, Late/Early, Late & Early and Present with Errors.

Piyush worked on attendance-based salary calculations, partial attendance weighting, late/early deductions and employee acknowledgment mechanisms.

Related payroll behavior includes employee-specific acknowledgment settings and Salary Slip fields. However, the exact completion and runtime verification status of every calculation path should not be assumed.

### Boundaries

Do not claim that every attendance status, deduction formula or attendance-processing workflow has been independently runtime-tested. Device-export processing does not establish live biometric hardware integration.

## Boundaries

Device work supports device-export file processing; it does not prove a live biometric terminal connection. A separate v16 Attendance Processor source contains invalid Python exception syntax and is not verified executable as supplied. Shift timings varied; do not state one as universal.
