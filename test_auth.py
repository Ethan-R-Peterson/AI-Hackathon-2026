import oci

config = oci.config.from_file("~/.oci/config")
identity_client = oci.identity.IdentityClient(config)
tenancy = identity_client.get_tenancy(config["tenancy"]).data
print("Tenancy name:", tenancy.name)