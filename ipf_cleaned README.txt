Total Records after cleaning went from 1 Million + to ( 650315 )

Event Filtering: Restricted the dataset exclusively to full three-lift powerlifting meets (Event == 'SBD' for Squat, Bench, and Deadlift).

Redundant Column Removal: Dropped non-essential location and metadata fields (State, MeetState, MeetTown), along with any completely empty (100% NaN) columns and accidental index columns.

Sparse Attempt Pruning: Removed individual, highly sparse attempt-by-attempt breakdown columns (such as Squat1 through Squat4, Bench1, etc.) while safely preserving the final peak performance metrics (Best3SquatKg, Best3BenchKg, and Best3DeadliftKg).

Critical Row Validation: Cleaned out rows missing fundamental target and body measurement data (TotalKg, BodyweightKg, Sex, and final lift values).

Type Conversion & Error Coercion: Standardized numeric fields (Age, BodyweightKg, lift totals, Dots, and Wilks) using numerical conversion to catch formatting errors cleanly.

Disqualification Removal: Filtered out athletes with a DQ (Disqualification) status to keep only valid, successful totals.

Temporal Filtering: Extracted the meet year from the date field and filtered the dataset to include only modern competitions from 2015 onwards (Year >= 2015), making the data more relevant and keeping file sizes manageable.

Text & Symbol Cleanup: Prepared category and weight class fields to handle modifier symbols (like stripping + signs from weight classes).