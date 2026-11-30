# Module 05 – Normalization Notes

## Task A – Functional Dependencies

From the five-row extract, the following dependencies are observed:

- job_id -> machine_id
- job_id -> technician
- machine_id -> site
- part_no -> part_price
- (job_id, part_no) -> all attributes in the job-part record

Important distinction:
The five-row extract shows these patterns, but a sample alone does not prove that every dependency is guaranteed by the business domain. The domain rules should confirm them.

## Task A – Anomalies

### Update anomaly
If the site of machine cnc-01 changes from Gütersloh to Bielefeld, every row containing cnc-01 must be updated. Otherwise, the same machine may appear with conflicting site values.

### Insert anomaly
A new part cannot be recorded independently if the table requires a job_id. The part must first be used in a job before its part number and price can be stored.

### Delete anomaly
If the only job using a particular part is deleted, the part number and its price may also be lost from the table.

## Task 1 – Functional Dependencies in the Dataset

- machine_id -> site
- part_no -> part_price
- job_id -> machine_id
- job_id -> technician
- job_id -> done_on

The composite key (job_id, part_no) identifies a job-part record.

## Pod Discussion

