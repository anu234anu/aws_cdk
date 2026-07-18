from aws_cdk import (
    Stack,
    SecretValue,
    pipelines,
    aws_codepipeline as codepipeline,
    aws_codepipeline_actions as codepipeline_actions
)

from constructs import Construct

from stacks.application_stage import ApplicationStage
from config.settings import ENVIRONMENTS


class PipelineStack(Stack):

    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        github_owner: str,
        github_repo: str,
        github_branch: str,
        codestar_connection_arn: str,
        environment_name: str,
        **kwargs
    ):

        super().__init__(scope, construct_id, **kwargs)

        ###########################################################
        # Source Action
        ###########################################################

        source = pipelines.CodePipelineSource.connection(
            repo_string=f"{github_owner}/{github_repo}",
            branch=github_branch,
            connection_arn=codestar_connection_arn
        )

        ###########################################################
        # Pipeline
        ###########################################################

        pipeline = pipelines.CodePipeline(
            self,
            f"{environment_name}-Pipeline",

            pipeline_name=f"{environment_name}-Pipeline",

            self_mutation=True,

            synth=pipelines.ShellStep(
                "Synth",

                input=source,

                commands=[

                    "python -m pip install --upgrade pip",

                    "pip install -r requirements.txt",

                    "npm install -g aws-cdk",

                    "cdk synth"

                ]
            )
        )
        ###########################################################
        # Application Stage
        ###########################################################

        application_stage = ApplicationStage(
            self,
            f"{environment_name}-ApplicationStage",
            environment=environment_name,
            env=ENVIRONMENTS[environment_name]["env"]
        )

        ###########################################################
        # Deploy Stage
        ###########################################################

        deployment = pipeline.add_stage(application_stage)
                ###########################################################
        # Manual Approval Before Production
        ###########################################################

        if environment_name == "prod":

            deployment.add_pre(
                pipelines.ManualApprovalStep(
                    "PromoteToProduction"
                )
            )
        