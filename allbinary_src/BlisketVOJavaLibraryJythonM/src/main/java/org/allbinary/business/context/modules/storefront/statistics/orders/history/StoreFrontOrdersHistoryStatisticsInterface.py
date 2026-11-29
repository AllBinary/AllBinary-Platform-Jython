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
# package org.allbinary.business.context.modules.storefront.statistics.orders.history

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface


# Java interface
@java_inherited_overloads
class StoreFrontOrdersHistoryStatisticsInterface(TableMappingInterface):
    

    def getNumberOfOrders(self):
        raise NotImplementedError()
    

    def getSubTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getShippingCost(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getTaxes(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
# from org.allbinary.business.user.commerce.money.Money import Money


