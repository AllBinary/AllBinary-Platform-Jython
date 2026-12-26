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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class TransactionResultInterface(object):
    

    def toString(self):
        raise NotImplementedError()

    def __str__(self):
        return self.toString()
    

    def getValues(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def getResult(self):
        raise NotImplementedError()
    

    def getPnRef(self):
        raise NotImplementedError()
    

    def getRespMsg(self):
        raise NotImplementedError()
    

    def getAvsAddr(self):
        raise NotImplementedError()
    

    def getAvsZip(self):
        raise NotImplementedError()
    

    def getOrigResult(self):
        raise NotImplementedError()
    

    def getStatus(self):
        raise NotImplementedError()
    

    def getFraudCode(self):
        raise NotImplementedError()
    

    def getFraudMsg(self):
        raise NotImplementedError()
    

    def getErrCode(self):
        raise NotImplementedError()
    

    def getScore(self):
        raise NotImplementedError()
    

    def getReason1(self):
        raise NotImplementedError()
    

    def getReason2(self):
        raise NotImplementedError()
    

    def getReason3(self):
        raise NotImplementedError()
    

    def getException1(self):
        raise NotImplementedError()
    

    def getException2(self):
        raise NotImplementedError()
    

    def getException3(self):
        raise NotImplementedError()
    

    def getException4(self):
        raise NotImplementedError()
    

    def getException5(self):
        raise NotImplementedError()
    

    def getException6(self):
        raise NotImplementedError()
    

    def getException7(self):
        raise NotImplementedError()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


