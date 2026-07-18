from aws_cdk import Environment

AWS_ACCOUNT = "995739391961"
AWS_REGION = "ap-south-1"   # Change if you're using another region

ENVIRONMENTS = {

    "dev": {

        "env": Environment(
            account=AWS_ACCOUNT,
            region=AWS_REGION
        ),

        "stack_name": "dev-application-stack"
    },

    "stage": {

        "env": Environment(
            account=AWS_ACCOUNT,
            region=AWS_REGION
        ),

        "stack_name": "stage-application-stack"
    },

    "prod": {

        "env": Environment(
            account=AWS_ACCOUNT,
            region=AWS_REGION
        ),

        "stack_name": "prod-application-stack"
    }
}