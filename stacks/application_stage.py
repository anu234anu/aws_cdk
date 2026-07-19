from aws_cdk import Stage

from constructs import Construct

from stacks.application_stack import ApplicationStack


class ApplicationStage(Stage):

    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        environment: str,
        **kwargs
    ):

        super().__init__(scope, construct_id, **kwargs)

        ApplicationStack(
            self,
            f"{environment}-application-stack",
            environment=environment
        )