import unittest
from src.Interface import Interface

class Test_Interface(unittest.TestCase):
    def setUp(self)   : pass
    def tearDown(self): pass
    
    def test_no_config(self):
        """! Test default config yaml file 
        """
        no_config_interface = Interface()
        self.assertEqual('config/config.yaml', no_config_interface.configfile)
        no_config_interface.loadConfig() 
        
    def test_config_init(self):
        """! Test providing an explicit config yaml 
        """
        interface = Interface(configfile='test/config.yaml')
        self.assertEqual('test/config.yaml', interface.configfile)
        interface.loadConfig() 
        self.assertIsInstance(interface.config, dict)
        
        self.assertIn('submodules', interface.config.keys())
        self.assertIn('GitHub'    , interface.config['submodules'])
        self.assertIn('JamesWCox' , interface.config['submodules']['GitHub'])

        self.assertIn('private'   , interface.config.keys())
        self.assertIn('GitHub'    , interface.config['private'])
        self.assertIn('JamesWCox' , interface.config['private']['GitHub'])

        self.assertIn('install'   , interface.config.keys())
        self.assertIn('GitHub'    , interface.config['install'])
        self.assertIn('JamesWCox' , interface.config['install']['GitHub'])

        self.assertIn('local'     , interface.config.keys())

def suite():
    suite = unittest.TestSuite()
    suite.addTest(Test_Interface('test_no_config'))
    suite.addTest(Test_Interface('test_config_init'))
    return suite

if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(suite())   
    