from hydraex import config
import hydraex.printer as printer
from hydraex import root
from base import Test

printer.show(5)
print(config)
print(config.root)
print(root)

test = Test(config.base)
test.print_config()
