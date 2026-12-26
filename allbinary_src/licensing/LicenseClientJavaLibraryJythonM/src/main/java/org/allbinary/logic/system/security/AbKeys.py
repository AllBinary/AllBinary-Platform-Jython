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
# package org.allbinary.logic.system.security

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbKeys(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return AbKeys.instance
    

    def __init__(self):
        AbKeys._init_fields(self)
    

    # throws LicensingException
    @java_hints(abeClientInformation="AbeClientInformationInterface", keyName="str")
    def getKey(self, abeClientInformation, keyName):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.AbeLicenseInterfaceFactory import AbeLicenseInterfaceFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        with java_monitor(self.lockObject):
            try:
                self.logUtil.putF("Getting Key: " + (keyName if keyName is not None else "null"), self, "getKey")
                if java_compare_to(keyName, "DirectX 8") == 0 or java_compare_to(keyName, "DirectX") == 0 or java_compare_to(keyName, "Low Level") == 0 or java_compare_to(keyName, "System Drivers") == 0:
                    return "Temp For Input Library"
                return AbeLicenseInterfaceFactory.getInstance().getLicenseInstance(abeClientInformation).getKey(keyName)
            except LicensingException as e:
                raise e
            except Exception as e:
                self.logUtil.put("Licensing Failure", self, "getKey()", e)
                raise LicensingException("Unknown License Failure")
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.AbeLicenseInterfaceFactory import AbeLicenseInterfaceFactory
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.thread.SynchObject import SynchObject


def _AbKeys_instance():
    return AbKeys()

lazy_static(AbKeys, "instance", _AbKeys_instance)

