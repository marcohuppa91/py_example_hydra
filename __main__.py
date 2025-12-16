from hydraex import config, root
print(config)
print(config.root)
print(root)
print(config.base)
import hydraex.printer as printer
printer.show(5)

from base import Test
test = Test(config.base)
test.print_config()
