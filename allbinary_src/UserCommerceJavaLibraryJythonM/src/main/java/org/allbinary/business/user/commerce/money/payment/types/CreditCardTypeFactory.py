# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.business.user.commerce.money.payment.types

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class CreditCardTypeFactory(object):
    instance = None

    def _init_fields(self):
        self.VISA = CreditCardType("Visa")
        self.MASTERCARD = CreditCardType("MasterCard")
        self.DISCOVER = CreditCardType("Discover")
        self.AMERICANEXPRESS = CreditCardType("AMX")

    def __init__(self):
        CreditCardTypeFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CreditCardTypeFactory.instance
from ab.org.allbinary.business.user.commerce.money.payment.types.CreditCardType import CreditCardType


def _CreditCardTypeFactory_instance():
    return CreditCardTypeFactory()

lazy_static(CreditCardTypeFactory, "instance", _CreditCardTypeFactory_instance)

