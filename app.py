#!/usr/bin/env python3

import aws_cdk as cdk

from stacks.network_stack import NetworkStack

import config.dev as dev


app = cdk.App()

NetworkStack(
    app,
    dev.STACK_NAME,
    env=cdk.Environment(
        account=dev.ACCOUNT,
        region=dev.REGION
    )
)

app.synth()