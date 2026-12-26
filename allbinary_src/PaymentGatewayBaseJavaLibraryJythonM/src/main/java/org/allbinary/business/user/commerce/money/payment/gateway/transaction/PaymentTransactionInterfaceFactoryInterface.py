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
# package org.allbinary.business.user.commerce.money.payment.gateway.transaction

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class PaymentTransactionInterfaceFactoryInterface(object):
    

    # throws Exception
    @java_hints(orderHistory="OrderHistory")
    def getInstance(self, orderHistory):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(tenderType="TenderType")
    def getSaleTransaction(self, tenderType):
        from ab.org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(tenderType="TenderType")
    def getCreditTransaction(self, tenderType):
        from ab.org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(tenderType="TenderType")
    def getAuthorizationTransaction(self, tenderType):
        from ab.org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(tenderType="TenderType")
    def getCaptureDelayedTransaction(self, tenderType):
        from ab.org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(tenderType="TenderType")
    def getVoidTransaction(self, tenderType):
        from ab.org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(tenderType="TenderType")
    def getInquiryTransaction(self, tenderType):
        from ab.org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
        raise NotImplementedError()
# from org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
# from org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType


