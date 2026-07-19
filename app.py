#!/usr/bin/env python3

import aws_cdk as cdk

from config.settings import ENVIRONMENTS
from stacks.pipeline_stack import PipelineStack

app = cdk.App()

###############################################################
# GitHub Configuration
###############################################################

GITHUB_OWNER = "anu234anu"

GITHUB_REPOSITORY = "aws_cdk"

CODESTAR_CONNECTION_ARN = (
    "arn:aws:codeconnections:ap-south-1:995739391961:connection/17711496-ee44-42a1-969d-913c0d0d3263"
)

###############################################################
# Dev Pipeline
###############################################################

PipelineStack(
    app,
    "DevPipelineStack",

    github_owner=GITHUB_OWNER,

    github_repo=GITHUB_REPOSITORY,

    github_branch="dev",

    codestar_connection_arn=CODESTAR_CONNECTION_ARN,

    environment_name="dev",

    env=ENVIRONMENTS["dev"]["env"]
)

###############################################################
# Stage Pipeline
###############################################################

PipelineStack(
    app,
    "StagePipelineStack",

    github_owner=GITHUB_OWNER,

    github_repo=GITHUB_REPOSITORY,

    github_branch="stage",

    codestar_connection_arn=CODESTAR_CONNECTION_ARN,

    environment_name="stage",

    env=ENVIRONMENTS["stage"]["env"]
)

###############################################################
# Production Pipeline
###############################################################

PipelineStack(
    app,
    "ProductionPipelineStack",

    github_owner=GITHUB_OWNER,

    github_repo=GITHUB_REPOSITORY,

    github_branch="main",

    codestar_connection_arn=CODESTAR_CONNECTION_ARN,

    environment_name="prod",

    env=ENVIRONMENTS["prod"]["env"]
)

app.synth()