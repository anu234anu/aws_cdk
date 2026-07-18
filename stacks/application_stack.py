from aws_cdk import (
    Stack,
    Tags
)

from constructs import Construct

from stacks.network import Network
from stacks.storage import Storage


class ApplicationStack(Stack):

    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        environment: str,
        **kwargs
    ):

        super().__init__(scope, construct_id, **kwargs)

        ############################################################
        # Network
        ############################################################

        self.network = Network(
            self,
            "Network"
        )

        ############################################################
        # Storage
        ############################################################

        self.storage = Storage(
            self,
            "Storage",
            environment
        )

        ############################################################
        # Tags
        ############################################################

        Tags.of(self).add(
            "Project",
            "AWS-CDK-Demo"
        )

        Tags.of(self).add(
            "Environment",
            environment
        )