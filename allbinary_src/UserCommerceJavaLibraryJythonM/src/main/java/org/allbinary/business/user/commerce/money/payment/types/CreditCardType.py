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



class CreditCardType(object):
    MAXLEN = 19

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
    

    def __init__(self, cardType):
        CreditCardType._init_fields(self)
        self.name = cardType
    

    def toString(self):
        return self.name

    def __str__(self):
        return self.toString()


