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
# package org.allbinary.business.user.commerce.money.payment.gateway

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface


class PaymentGatewayEncryptedMapping(TableMappingInterface):

    def _init_fields(self):
        if "paymentGatewayInterface" not in vars(self): self.paymentGatewayInterface = None
    

    @java_hints(paymentGatewayInterface="PaymentGatewayInterface")
    def __init__(self, paymentGatewayInterface):
        PaymentGatewayEncryptedMapping._init_fields(self)
        self.paymentGatewayInterface = paymentGatewayInterface
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.paymentGatewayInterface.toHashMap(True)
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.paymentGatewayInterface.toVector(True)
    

    # throws Exception
    def getKey(self):
        return self.paymentGatewayInterface.getKey()
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


