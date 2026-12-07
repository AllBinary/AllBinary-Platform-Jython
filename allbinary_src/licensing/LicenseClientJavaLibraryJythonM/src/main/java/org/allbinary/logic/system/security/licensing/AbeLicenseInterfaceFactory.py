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

from ab.java.lang.JavaRuntimeStatic import java_predicate
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.util.Date import Date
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
    def getLicenseInstance(self, abeClientInformation):
        if self.isTimeToGetKey():
            return self.get(abeClientInformation)
        else:
            return self.abeLicenseInterface
    

    # throws LicensingException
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
                self.logUtil.putF("Default Key: " + unicode(self.abeLicenseInterface.getKey(AbeClientInformationData.getInstance().KEY)), self, self.commonStrings.GET)
            return self.abeLicenseInterface
        except OSError as e:
            self.logUtil.put("Licensing IO Error", self, self.commonStrings.GET, e)
            raise LicensingException("License Server Connection Error")
        except Exception as e:
            self.logUtil.put("Licensing Failure", self, self.commonStrings.GET, e)
            raise LicensingException("Unknown License Failure: " + __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self)))
    

    def isTimeToGetKey(self):
        from ab.org.allbinary.logic.system.security.licensing.AbeNoLicense import AbeNoLicense
        calendar = Calendar.getInstance()
        currentTime = calendar.getTimeInMillis()
        if self.abeLicenseInterface is None or self.abeLicenseInterface == AbeNoLicense.getInstance() or not (java_predicate(self.abeLicenseInterface, "hasKey")) or self.isCheck() or currentTime - self.checkPeriod > self.time:
            self.abeLicenseInterface = None
            self.time = currentTime
            return True
        else:
            return False
    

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

