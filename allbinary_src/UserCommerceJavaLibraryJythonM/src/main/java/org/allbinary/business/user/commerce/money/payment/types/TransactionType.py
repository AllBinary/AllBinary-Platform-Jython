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



class TransactionType(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
    

    def __init__(self, name):
        TransactionType._init_fields(self)
        self.name = name
    

    def isEqual(self, transactionType):
        if ((unicode(self) > unicode(transactionType)) - (unicode(self) < unicode(transactionType))) == 0:
            return True
        else:
            return False
    

    def toString(self):
        return self.name

    def __str__(self):
        return self.toString()


