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
# package org.allbinary.business.user.commerce.inventory.basket

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class BasketInterface(object):
    

    def addItem(self, id, num):
        raise NotImplementedError()
    

    def removeItem(self, id):
        raise NotImplementedError()
    

    def adjustItem(self, id, num):
        raise NotImplementedError()
    

    def getTotalWeight(self):
        raise NotImplementedError()
    

    def getNumberOfItems(self):
        raise NotImplementedError()
    

    def getIds(self):
        from ab.java.util.Set import Set
        raise NotImplementedError()
    

    def getItems(self):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
    

    def getNumberOf(self, product):
        raise NotImplementedError()
    

    # throws MoneyException
    def getSubTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException


