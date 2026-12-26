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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TransactionTypeFactory(object):
    instance = None

    def _init_fields(self):
        self.SALE = TransactionType("Sale")
        self.CREDIT = TransactionType("Credit")
        self.AUTHORIZATION = TransactionType("Authorization")
        self.DELAYEDCAPTURE = TransactionType("Delayed Capture")
        self.VOID = TransactionType("Void")
        self.INQUIRY = TransactionType("Inquiry")

    def __init__(self):
        TransactionTypeFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return TransactionTypeFactory.instance
from ab.org.allbinary.business.user.commerce.money.payment.types.TransactionType import TransactionType


def _TransactionTypeFactory_instance():
    return TransactionTypeFactory()

lazy_static(TransactionTypeFactory, "instance", _TransactionTypeFactory_instance)

