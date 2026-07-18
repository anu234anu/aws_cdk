from constructs import Construct

from aws_cdk import (
    CfnOutput,
    aws_ec2 as ec2
)


class Network(Construct):

    def __init__(self, scope: Construct, construct_id: str):

        super().__init__(scope, construct_id)

        ############################################################
        # VPC
        ############################################################

        self.vpc = ec2.Vpc(
            self,
            "DemoVpc",

            vpc_name="demo-vpc",

            ip_addresses=ec2.IpAddresses.cidr("10.0.0.0/16"),

            max_azs=2,

            nat_gateways=0,

            subnet_configuration=[
                ec2.SubnetConfiguration(
                    name="Public",
                    subnet_type=ec2.SubnetType.PUBLIC,
                    cidr_mask=24
                )
            ]
        )

        ############################################################
        # Security Group
        ############################################################

        self.security_group = ec2.SecurityGroup(
            self,
            "ApplicationSecurityGroup",

            vpc=self.vpc,

            allow_all_outbound=True,

            description="Application Security Group"
        )

        ############################################################
        # SSH
        ############################################################

        self.security_group.add_ingress_rule(
            peer=ec2.Peer.any_ipv4(),
            connection=ec2.Port.tcp(22),
            description="SSH"
        )

        ############################################################
        # HTTP
        ############################################################

        self.security_group.add_ingress_rule(
            peer=ec2.Peer.any_ipv4(),
            connection=ec2.Port.tcp(80),
            description="HTTP"
        )

        ############################################################
        # HTTPS
        ############################################################

        self.security_group.add_ingress_rule(
            peer=ec2.Peer.any_ipv4(),
            connection=ec2.Port.tcp(443),
            description="HTTPS"
        )

        ############################################################
        # Outputs
        ############################################################

        CfnOutput(
            self,
            "VpcId",
            value=self.vpc.vpc_id
        )

        CfnOutput(
            self,
            "SecurityGroupId",
            value=self.security_group.security_group_id
        )