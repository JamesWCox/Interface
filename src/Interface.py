import subprocess
import traceback
import yaml
import pprint

class Interface:
    def __init__(self, **kwargs):
        self.configfile = kwargs.get('configfile', 'config/config.yaml')
        ## Configuration data
        self.config = None
        self.url = dict()
        self.url['GitHub'] = 'https://github.com'
        self.url['GitLab'] = 'https://gitlab.com'

    def loadConfig(self):
        if self.config is None:
            try:
                with open(self.configfile, 'r') as f:
                    self.config = yaml.safe_load(f)
            except Exception as e:
                print('Exception: {} \nTraceback: {}'.format(e, traceback.format_exc() ) )
        else:
            print('Configuration is already loaded. Aborting load.')

    def dumpConfig(self):
        pprint.pprint('config: \n{}'.format(self.config))

        if isinstance(self.config, dict):
            print('Groups: ')
            for group, services in self.config.items(): 
                print('Group: {}'.format(group) )
                if group == 'local':
                    print('Skipping local repos') 
                    continue
                for service, account in services.items():
                    print('   - Service: {}'.format(service) )
                    for acct, repos in account.items():
                        print('     - account: {}'.format(acct))
                        repo_list = repos
                        [ print('       - repo : {}'.format(repo)) for repo in repo_list ]
        else:
            print('No config file loaded.')
                
    def __call__(self):
        for group, services in self.config.items(): 
            print('Group: {}'.format(group) )
            if group == 'local':
                print('Skipping local repos') 
                continue
            for service, account in services.items():
                #print('   - Service: {}'.format(service) )
                for acct, repos in account.items():
                    #print('     - account: {}'.format(acct))
                    repo_list = repos
                    #[ print('       - repo : {}'.format(repo)) for repo in repo_list ]
                    for repo in repo_list:
                        print(' \t >> git clone {service}/{acct}/{repo}'.format(service=self.url[service], acct=acct, repo=repo))
                        subprocess.run(["git", "clone", '{service}/{acct}/{repo}'.format(service=self.url[service], acct=acct, repo=repo) ]) 
                
if __name__=='__main__':
    i = Interface(configfile='test/config.yaml')
    i.loadConfig()
    i.dumpConfig()
    #i()

