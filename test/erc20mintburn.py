from glider import *
from src.erc20 import erc20


def query():
    """
    @title: ERC20 mint/burn labels.
    @description: The query finds most of the ERC20 tokens that have mint/burn functionality by utilizing common heuristics, such as contract names in popular libraries, function names, and logic.
    @tags: ERC20, Tokens.
    @author: aviggiano.
    @references: https://eips.ethereum.org/EIPS/eip-20.
    """

    names = ["mint", "mintTo", "burn", "burnFrom"]

    return erc20().with_one_of_the_function_names(names).exec(100)
