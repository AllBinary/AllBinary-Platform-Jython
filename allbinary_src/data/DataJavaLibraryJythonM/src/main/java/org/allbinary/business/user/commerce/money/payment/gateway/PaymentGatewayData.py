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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PaymentGatewayData(object):
    CRYPTNUM = 5
    ID = None
    NAME = None
    VALUE = None
    PAYMENTTRANSACTIONINTERFACEFACTORYINTERFACE = None
    PAYMENTPROCESSORINTERFACEFACTORYINTERFACE = None
    MODE = None
    SERVERPROTOCOL = None
    SERVER = None
    SERVERPORT = None
    SERVERPATH = None
    TESTPROTOCOL = None
    TESTSERVER = None
    TESTPORT = None
    TESTPATH = None
    TIMEOUT = None
    PROXYPROTOCOL = None
    PROXYSERVER = None
    PROXYPATH = None
    PROXYUSERNAME = None
    PROXYPASSWORD = None
    PROXYPORT = None
    PROXYTIMEOUT = None
    SPECIAL1 = None
    SPECIAL2 = None
    SPECIAL3 = None
    SPECIAL4 = None
    SPECIAL5 = None
    SPECIAL6 = None
    SPECIAL7 = None
    SPECIAL8 = None
    SPECIAL9 = None

    def _init_fields(self):
        if "key" not in vars(self): self.key = None
    

    @java_hints(value="str")
    def __init__(self, value):
        PaymentGatewayData._init_fields(self)
        self.key = value
    

    def toString(self):
        return self.key

    def __str__(self):
        return self.toString()


def _PaymentGatewayData_ID():
    return PaymentGatewayData("PAYMENTGATEWAY_ID")

lazy_static(PaymentGatewayData, "ID", _PaymentGatewayData_ID)

def _PaymentGatewayData_NAME():
    return PaymentGatewayData("PAYMENTGATEWAY_NAME")

lazy_static(PaymentGatewayData, "NAME", _PaymentGatewayData_NAME)

def _PaymentGatewayData_VALUE():
    return PaymentGatewayData("PAYMENTGATEWAY_VALUE")

lazy_static(PaymentGatewayData, "VALUE", _PaymentGatewayData_VALUE)

def _PaymentGatewayData_PAYMENTTRANSACTIONINTERFACEFACTORYINTERFACE():
    return PaymentGatewayData("PAYMENTGATEWAY_PAYMENTTRANSACTIONINTERFACEFACTORYINTERFACE")

lazy_static(PaymentGatewayData, "PAYMENTTRANSACTIONINTERFACEFACTORYINTERFACE", _PaymentGatewayData_PAYMENTTRANSACTIONINTERFACEFACTORYINTERFACE)

def _PaymentGatewayData_PAYMENTPROCESSORINTERFACEFACTORYINTERFACE():
    return PaymentGatewayData("PAYMENTGATEWAY_PAYMENTPROCESSORINTERFACEFACTORYINTERFACE")

lazy_static(PaymentGatewayData, "PAYMENTPROCESSORINTERFACEFACTORYINTERFACE", _PaymentGatewayData_PAYMENTPROCESSORINTERFACEFACTORYINTERFACE)

def _PaymentGatewayData_MODE():
    return PaymentGatewayData("MODE")

lazy_static(PaymentGatewayData, "MODE", _PaymentGatewayData_MODE)

def _PaymentGatewayData_SERVERPROTOCOL():
    return PaymentGatewayData("SERVERPROTOCOL")

lazy_static(PaymentGatewayData, "SERVERPROTOCOL", _PaymentGatewayData_SERVERPROTOCOL)

def _PaymentGatewayData_SERVER():
    return PaymentGatewayData("SERVER")

lazy_static(PaymentGatewayData, "SERVER", _PaymentGatewayData_SERVER)

def _PaymentGatewayData_SERVERPORT():
    return PaymentGatewayData("SERVERPORT")

lazy_static(PaymentGatewayData, "SERVERPORT", _PaymentGatewayData_SERVERPORT)

def _PaymentGatewayData_SERVERPATH():
    return PaymentGatewayData("SERVERPATH")

lazy_static(PaymentGatewayData, "SERVERPATH", _PaymentGatewayData_SERVERPATH)

def _PaymentGatewayData_TESTPROTOCOL():
    return PaymentGatewayData("TESTSERVERPROTOCOL")

lazy_static(PaymentGatewayData, "TESTPROTOCOL", _PaymentGatewayData_TESTPROTOCOL)

def _PaymentGatewayData_TESTSERVER():
    return PaymentGatewayData("TESTSERVER")

lazy_static(PaymentGatewayData, "TESTSERVER", _PaymentGatewayData_TESTSERVER)

def _PaymentGatewayData_TESTPORT():
    return PaymentGatewayData("TESTPORT")

lazy_static(PaymentGatewayData, "TESTPORT", _PaymentGatewayData_TESTPORT)

def _PaymentGatewayData_TESTPATH():
    return PaymentGatewayData("TESTSERVERPATH")

lazy_static(PaymentGatewayData, "TESTPATH", _PaymentGatewayData_TESTPATH)

def _PaymentGatewayData_TIMEOUT():
    return PaymentGatewayData("TIMEOUT")

lazy_static(PaymentGatewayData, "TIMEOUT", _PaymentGatewayData_TIMEOUT)

def _PaymentGatewayData_PROXYPROTOCOL():
    return PaymentGatewayData("PROXYPROTOCOL")

lazy_static(PaymentGatewayData, "PROXYPROTOCOL", _PaymentGatewayData_PROXYPROTOCOL)

def _PaymentGatewayData_PROXYSERVER():
    return PaymentGatewayData("PROXYSERVER")

lazy_static(PaymentGatewayData, "PROXYSERVER", _PaymentGatewayData_PROXYSERVER)

def _PaymentGatewayData_PROXYPATH():
    return PaymentGatewayData("PROXYPATH")

lazy_static(PaymentGatewayData, "PROXYPATH", _PaymentGatewayData_PROXYPATH)

def _PaymentGatewayData_PROXYUSERNAME():
    return PaymentGatewayData("PROXYUSERNAME")

lazy_static(PaymentGatewayData, "PROXYUSERNAME", _PaymentGatewayData_PROXYUSERNAME)

def _PaymentGatewayData_PROXYPASSWORD():
    return PaymentGatewayData("PROXYPASSWORD")

lazy_static(PaymentGatewayData, "PROXYPASSWORD", _PaymentGatewayData_PROXYPASSWORD)

def _PaymentGatewayData_PROXYPORT():
    return PaymentGatewayData("PROXYPORT")

lazy_static(PaymentGatewayData, "PROXYPORT", _PaymentGatewayData_PROXYPORT)

def _PaymentGatewayData_PROXYTIMEOUT():
    return PaymentGatewayData("PROXYTIMEOUT")

lazy_static(PaymentGatewayData, "PROXYTIMEOUT", _PaymentGatewayData_PROXYTIMEOUT)

def _PaymentGatewayData_SPECIAL1():
    return PaymentGatewayData("SPECIAL1")

lazy_static(PaymentGatewayData, "SPECIAL1", _PaymentGatewayData_SPECIAL1)

def _PaymentGatewayData_SPECIAL2():
    return PaymentGatewayData("SPECIAL2")

lazy_static(PaymentGatewayData, "SPECIAL2", _PaymentGatewayData_SPECIAL2)

def _PaymentGatewayData_SPECIAL3():
    return PaymentGatewayData("SPECIAL3")

lazy_static(PaymentGatewayData, "SPECIAL3", _PaymentGatewayData_SPECIAL3)

def _PaymentGatewayData_SPECIAL4():
    return PaymentGatewayData("SPECIAL4")

lazy_static(PaymentGatewayData, "SPECIAL4", _PaymentGatewayData_SPECIAL4)

def _PaymentGatewayData_SPECIAL5():
    return PaymentGatewayData("SPECIAL5")

lazy_static(PaymentGatewayData, "SPECIAL5", _PaymentGatewayData_SPECIAL5)

def _PaymentGatewayData_SPECIAL6():
    return PaymentGatewayData("SPECIAL6")

lazy_static(PaymentGatewayData, "SPECIAL6", _PaymentGatewayData_SPECIAL6)

def _PaymentGatewayData_SPECIAL7():
    return PaymentGatewayData("SPECIAL7")

lazy_static(PaymentGatewayData, "SPECIAL7", _PaymentGatewayData_SPECIAL7)

def _PaymentGatewayData_SPECIAL8():
    return PaymentGatewayData("SPECIAL8")

lazy_static(PaymentGatewayData, "SPECIAL8", _PaymentGatewayData_SPECIAL8)

def _PaymentGatewayData_SPECIAL9():
    return PaymentGatewayData("SPECIAL9")

lazy_static(PaymentGatewayData, "SPECIAL9", _PaymentGatewayData_SPECIAL9)

