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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.data.tables.BasicDataTableInterface import BasicDataTableInterface


# Java interface
@java_inherited_overloads
class PaymentEntityInterface(BasicDataTableInterface):
    

    def getLastId(self, userName):
        raise NotImplementedError()
    

    def setDefault(self, userName, index):
        raise NotImplementedError()
    

    def getDefault(self, userName):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentInterface import PaymentInterface
        raise NotImplementedError()
    

    def get(self, userName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def add(self, userName, paymentInterface):
        from ab.org.allbinary.business.user.commerce.money.payment.PaymentInterface import PaymentInterface
        raise NotImplementedError()
    

    def remove(self, userName, index):
        raise NotImplementedError()
    

    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.commerce.money.payment.PaymentInterface import PaymentInterface


