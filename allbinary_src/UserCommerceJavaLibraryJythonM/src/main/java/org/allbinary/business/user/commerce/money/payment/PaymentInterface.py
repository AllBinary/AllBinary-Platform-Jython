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
# package org.allbinary.business.user.commerce.money.payment

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class PaymentInterface(object):
    

    @java_hints(value="str")
    def setName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setType(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setExpiration(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setNumber(self, value):
        raise NotImplementedError()
    

    def getId(self):
        raise NotImplementedError()
    

    def getName(self):
        raise NotImplementedError()
    

    def getType(self):
        raise NotImplementedError()
    

    def getExpiration(self):
        raise NotImplementedError()
    

    def getEncryption(self):
        raise NotImplementedError()
    

    def getNumber(self):
        raise NotImplementedError()
    

    def getLastFour(self):
        raise NotImplementedError()
    

    def isDefault(self):
        raise NotImplementedError()


