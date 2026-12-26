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
from ab.java.lang.JavaRuntimeStatic import java_static_block
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicPaymentTypeUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.paymentTypeVector = BasicArrayListD()
    

    @staticmethod
    def _static_init():
        pass
    

    @staticmethod
    def getInstance():
        return BasicPaymentTypeUtil.instance
    

    def __init__(self):
        BasicPaymentTypeUtil._init_fields(self)
    

    @java_hints(paymentType="BasicPaymentType")
    def add(self, paymentType):
        self.paymentTypeVector.add(paymentType)
    

    # throws Exception
    @java_hints(paymentTypeString="str")
    def get(self, paymentTypeString):
        size = self.paymentTypeVector.size()
        for i in range(0, size):
            paymentType = self.paymentTypeVector.get(i)
            if java_compare_to(paymentType.getName(), paymentTypeString) == 0:
                return paymentType
        raise Exception("Unknown PaymentType: " + (paymentTypeString if paymentTypeString is not None else "null"))
    

    @java_hints(paymentType="BasicPaymentType")
    def isContain(self, paymentType):
        return self.paymentTypeVector.contains(paymentType)
    

    @java_hints(a_PaymentTypeVector="BasicArrayList")
    def difference(self, a_PaymentTypeVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        diff = BasicArrayListD()
        size = self.paymentTypeVector.size()
        for i in range(0, size):
            paymentType = self.paymentTypeVector.get(i)
            if not (a_PaymentTypeVector.contains(paymentType)):
                diff.add(paymentType)
        return diff
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil


def _BasicPaymentTypeUtil_instance():
    return BasicPaymentTypeUtil()

lazy_static(BasicPaymentTypeUtil, "instance", _BasicPaymentTypeUtil_instance)

java_static_block(BasicPaymentTypeUtil)

