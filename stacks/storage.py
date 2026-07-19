from constructs import Construct

from aws_cdk import (
    RemovalPolicy,
    CfnOutput,
    aws_s3 as s3
)


class Storage(Construct):

    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        environment: str
    ):

        super().__init__(scope, construct_id)

        ############################################################
        # Artifact Bucket
        ############################################################

        self.artifact_bucket = s3.Bucket(
            self,
            "ArtifactBucket",

            bucket_name=f"{environment}-cdk-demo-artifacts-{scope.account}",

            versioned=True,

            encryption=s3.BucketEncryption.S3_MANAGED,

            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,

            enforce_ssl=True,

            removal_policy=RemovalPolicy.DESTROY,

            auto_delete_objects=True
        )

        ############################################################
        # Output
        ############################################################

        CfnOutput(
            self,
            "BucketName",
            value=self.artifact_bucket.bucket_name
        )