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
# package org.allbinary.data.tables.user.commerce.money.payment

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tables.BasicDataTableInterface import BasicDataTableInterface


# Java interface
@java_inherited_overloads
class PaymentEntityInterface(BasicDataTableInterface):
    

    @java_hints(userName="str")
    def getLastId(self, userName):
        raise NotImplementedError()
    

    @java_hints(userName="str", index="int")
    def setDefault(self, userName, index):
        raise NotImplementedError()
    

    @java_hints(userName="str")
    def getDefault(self, userName):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentInterface import PaymentInterface
        raise NotImplementedError()
    

    @java_hints(userName="str")
    def get(self, userName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    @java_hints(userName="str", paymentInterface="PaymentInterface")
    def add(self, userName, paymentInterface):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentInterface import PaymentInterface
        raise NotImplementedError()
    

    @java_hints(userName="str", index="int")
    def remove(self, userName, index):
        raise NotImplementedError()
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.commerce.money.payment.PaymentInterface import PaymentInterface


