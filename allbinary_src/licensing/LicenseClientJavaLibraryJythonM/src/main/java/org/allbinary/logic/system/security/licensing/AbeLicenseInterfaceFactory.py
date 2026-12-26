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
# package org.allbinary.logic.system.security.licensing

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbeLicenseInterfaceFactory(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.time = 0
        self.check = False
        self.checkPeriod = 36000000
        self.abeLicenseInterface = None
    

    @staticmethod
    def getInstance():
        return AbeLicenseInterfaceFactory.SINGLETON
    

    def __init__(self):
        AbeLicenseInterfaceFactory._init_fields(self)
    

    # throws LicensingException
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def getLicenseInstance(self, abeClientInformation):
        if self.isTimeToGetKey():
            return self.get(abeClientInformation)
        else:
            return self.abeLicenseInterface
    

    # throws LicensingException
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def get(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeNoLicense import AbeNoLicense
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationData import AbeClientInformationData
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.system.security.licensing.client.AbeLicenseClient import AbeLicenseClient
        try:
            self.logUtil.putF("Getting Keys", self, self.commonStrings.GET)
            self.abeLicenseInterface = AbeNoLicense.getInstance()
            licenseClient = AbeLicenseClient()
            self.abeLicenseInterface = licenseClient.get(abeClientInformation)
            if self.abeLicenseInterface is not None:
                self.logUtil.putF("Default Key: " + (_js if [_js for _js in (self.abeLicenseInterface.getKey(AbeClientInformationData.getInstance().KEY),)][0] is not None else "null"), self, self.commonStrings.GET)
            return self.abeLicenseInterface
        except OSError as e:
            self.logUtil.put("Licensing IO Error", self, self.commonStrings.GET, e)
            raise LicensingException("License Server Connection Error")
        except Exception as e:
            self.logUtil.put("Licensing Failure", self, self.commonStrings.GET, e)
            raise LicensingException("Unknown License Failure: " + (_js if [_js for _js in (__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)),)][0] is not None else "null"))
    

    def isTimeToGetKey(self):
        from ab.org.allbinary.logic.system.security.licensing.AbeNoLicense import AbeNoLicense
        calendar = Calendar.getInstance()
        currentTime = calendar.getTimeInMillis()
        if self.abeLicenseInterface is None or self.abeLicenseInterface is AbeNoLicense.getInstance() or not (java_predicate(self.abeLicenseInterface, "hasKey")) or self.isCheck() or (_jw if [_jw for _jw in (currentTime - self.checkPeriod,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000) > self.time:
            self.abeLicenseInterface = None
            self.time = currentTime
            return True
        else:
            return False
    

    @java_hints(check="bool")
    def setCheck(self, check):
        self.check = check
    

    def isCheck(self):
        return self.check
# from java.io.IOException import IOException
# from java.util.Calendar import Calendar
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.client.AbeLicenseClient import AbeLicenseClient
# from org.allbinary.string.CommonStrings import CommonStrings


def _AbeLicenseInterfaceFactory_SINGLETON():
    return AbeLicenseInterfaceFactory()

lazy_static(AbeLicenseInterfaceFactory, "SINGLETON", _AbeLicenseInterfaceFactory_SINGLETON)

