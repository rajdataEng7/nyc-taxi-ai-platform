# IAM Role for Redshift to access S3
resource "aws_iam_role" "redshift_role" {
  name = "nyc-taxi-redshift-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "redshift.amazonaws.com"
        }
      }
    ]
  })
}

# Attach AmazonS3ReadOnlyAccess policy to Redshift Role
resource "aws_iam_role_policy_attachment" "redshift_s3_read" {
  role       = aws_iam_role.redshift_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess"
}

# Redshift Cluster
resource "aws_redshift_cluster" "data_warehouse" {
  cluster_identifier = "nyc-taxi-dwh"
  database_name      = "nyctaxi"
  master_username    = "awsuser"
  master_password    = "SecurePass123!" # In a real project, use AWS Secrets Manager
  node_type          = "dc2.large"      # Cheapest node type for testing
  cluster_type       = "single-node"    # 1 node for testing to save costs
  skip_final_snapshot= true             # Allows us to destroy it without taking a backup

  iam_roles = [aws_iam_role.redshift_role.arn]
}
