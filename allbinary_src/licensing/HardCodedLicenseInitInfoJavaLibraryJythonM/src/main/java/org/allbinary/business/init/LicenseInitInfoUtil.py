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
# package org.allbinary.business.init

from __future__ import absolute_import, division, print_function, unicode_literals

import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LicenseInitInfoUtil(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        self.INITFILENAME = "licenseinitdata.dat"
        self.ABOUT = "about"
        self.PRIVACY_POLICY = "privacy_policy"
        self.OFFICIAL_ALLBINARY_SERVICES_SERVER = "https://services.allbinary.com/LicServ/serverssl.php"
    

    @staticmethod
    def getInstance():
        return LicenseInitInfoUtil.instance
    

    def setFilePath(self, filePath):
        with self._lock:
            return LicenseInitInfoUtil.__dict__["_setFilePath_unlocked"].__get__(self, LicenseInitInfoUtil)(filePath)

    def _setFilePath_unlocked(self, filePath):
        pass
    

    def __init__(self):
        LicenseInitInfoUtil._init_fields(self)
    

    # throws Exception
    def write(self, initData):
        with self._lock:
            return LicenseInitInfoUtil.__dict__["_write_unlocked"].__get__(self, LicenseInitInfoUtil)(initData)

    def _write_unlocked(self, initData):
        pass
    

    # throws Exception
    def read(self):
        with self._lock:
            return LicenseInitInfoUtil.__dict__["_read_unlocked"].__get__(self, LicenseInitInfoUtil)()

    def _read_unlocked(self):
        return self.readAgain(0)
    

    # throws Exception
    def readAgain(self, initializeCounter):
        with self._lock:
            return LicenseInitInfoUtil.__dict__["_readAgain_unlocked"].__get__(self, LicenseInitInfoUtil)(initializeCounter)

    def _readAgain_unlocked(self, initializeCounter):
        from ab.org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
        licenseInitInfo = LicenseInitInfo()
        licenseInitInfo.clearServers()
        licenseInitInfo.addServer(self.OFFICIAL_ALLBINARY_SERVICES_SERVER)
        return licenseInitInfo


def _LicenseInitInfoUtil_instance():
    return LicenseInitInfoUtil()

lazy_static(LicenseInitInfoUtil, "instance", _LicenseInitInfoUtil_instance)

