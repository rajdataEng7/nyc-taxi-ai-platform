# Bronze Layer - Raw Data
resource "aws_s3_bucket" "bronze" {
  bucket = "nyc-taxi-bronze-raj"
}

# Silver Layer - Processed Data
resource "aws_s3_bucket" "silver" {
  bucket = "nyc-taxi-silver-raj"
}

# Gold Layer - Curated Data
resource "aws_s3_bucket" "gold" {
  bucket = "nyc-taxi-gold-raj"
}
