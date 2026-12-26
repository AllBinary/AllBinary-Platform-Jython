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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LicenseInitInfoUtil(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil = LogUtil.getInstance()
        self.stringUtil = StringUtil.getInstance()
        self.INITFILENAME = "licenseinitdata.dat"
        self.ABOUT = "about"
        self.PRIVACY_POLICY = "privacy_policy"
        self.filePath = self.stringUtil.EMPTY_STRING

    def __init__(self):
        LicenseInitInfoUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return LicenseInitInfoUtil.instance
    

    @java_hints(filePath="str")
    def setFilePath(self, filePath):
        with self._lock:
            return LicenseInitInfoUtil.__dict__["_setFilePath_unlocked"].__get__(self, LicenseInitInfoUtil)(filePath)

    @java_hints(filePath="str")
    def _setFilePath_unlocked(self, filePath):
        self.filePath = filePath
    

    # throws Exception
    @java_hints(initData="LicenseInitInfo")
    def write(self, initData):
        with self._lock:
            return LicenseInitInfoUtil.__dict__["_write_unlocked"].__get__(self, LicenseInitInfoUtil)(initData)

    @java_hints(initData="LicenseInitInfo")
    def _write_unlocked(self, initData):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
        from ab.org.allbinary.logic.system.security.crypt.DatabaseEncoder import DatabaseEncoder
        from ab.org.allbinary.logic.system.security.crypt.WeakCrypt import WeakCrypt
        if self.filePath == self.stringUtil.EMPTY_STRING:
            self.filePath = (_js if [_js for _js in (URLGLOBALS.getMainPath(),)][0] is not None else "null") + (_js if [_js for _js in (PATH_GLOBALS.getInstance().INIT_PATH,)][0] is not None else "null")
        try:
            tsUtil = TsUtil.getInstance()
            dataOutputStream = DataOutputStreamFactory.getInstance().getInstance(self.filePath, self.INITFILENAME)
            licenseIdCrypted = tsUtil.getByteArray(WeakCrypt(1).encrypt(initData.getLicenseId()))
            dataOutputStream.writeUTF(DatabaseEncoder.encode(licenseIdCrypted))
            numberOfLicenseServers = initData.getNumberOfServers()
            dataOutputStream.writeInt(numberOfLicenseServers)
            licenseServerCrypted = None
            for index in range(0, numberOfLicenseServers):
                licenseServerCrypted = tsUtil.getByteArray(WeakCrypt(3).encrypt(initData.getServer(index)))
                dataOutputStream.writeUTF(DatabaseEncoder.encode(licenseServerCrypted))
        except Exception as e:
            self.logUtil.put("Command Failed: " + (self.INITFILENAME if self.INITFILENAME is not None else "null"), self, "write", e)
            FileStreamFactory.getInstance().delete(self.filePath, self.INITFILENAME)
            raise e
    

    # throws Exception
    def read(self):
        with self._lock:
            return LicenseInitInfoUtil.__dict__["_read_unlocked"].__get__(self, LicenseInitInfoUtil)()

    def _read_unlocked(self):
        return self.readAgain(0)
    

    # throws Exception
    @java_hints(initializeCounter="int")
    def readAgain(self, initializeCounter):
        with self._lock:
            return LicenseInitInfoUtil.__dict__["_readAgain_unlocked"].__get__(self, LicenseInitInfoUtil)(initializeCounter)

    @java_hints(initializeCounter="int")
    def _readAgain_unlocked(self, initializeCounter):
        from ab.org.allbinary.business.init.LicenseInitInfo import LicenseInitInfo
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.AbDataInputStream import AbDataInputStream
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.crypt.DatabaseEncoder import DatabaseEncoder
        from ab.org.allbinary.logic.system.security.crypt.WeakCrypt import WeakCrypt
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        METHOD_NAME = "readAgain"
        if self.filePath == self.stringUtil.EMPTY_STRING:
            self.filePath = (_js if [_js for _js in (URLGLOBALS.getMainPath(),)][0] is not None else "null") + (_js if [_js for _js in (PATH_GLOBALS.getInstance().INIT_PATH,)][0] is not None else "null")
        try:
            self.logUtil.putF("LicenseInitInfo File: " + (self.INITFILENAME if self.INITFILENAME is not None else "null"), self, METHOD_NAME)
            fileStreamFactory = FileStreamFactory.getInstance()
            iFile = fileStreamFactory.getFileInputStreamInstance(self.filePath, self.INITFILENAME)
            if iFile is not None:
                iData = AbDataInputStream(iFile)
                initInfo = LicenseInitInfo()
                decodedByteArray = DatabaseEncoder.decode(iData.readUTF())
                licenseIdDecoded = java_new_string(decodedByteArray)
                initInfo.setLicenseId(WeakCrypt(1).decrypt(licenseIdDecoded))
                numberOfLicenseServers = iData.readInt()
                NEXT_FILE = unicode(StringMaker().append(CommonLabels.getInstance().NEXT).append(" License Server From File: "))
                licenseServerDecoded = None
                for index in range(0, numberOfLicenseServers):
                    decodedByteArray = DatabaseEncoder.decode(iData.readUTF())
                    licenseServerDecoded = java_new_string(decodedByteArray)
                    initInfo.setServer(WeakCrypt(3).decrypt(licenseServerDecoded), index)
                    self.logUtil.putF((NEXT_FILE if NEXT_FILE is not None else "null") + (_js if [_js for _js in (initInfo.getServer(index),)][0] is not None else "null"), self, METHOD_NAME)
                return initInfo
            else:
                raise Exception("Could Not Load License InitInfo: " + (self.INITFILENAME if self.INITFILENAME is not None else "null"))
        except Exception as e:
            try:
                self.logUtil.put("Command Failed: " + (self.INITFILENAME if self.INITFILENAME is not None else "null"), self, METHOD_NAME, e)
            except Exception as e2:
                self.logUtil.put("LicenseInitInfo Read Retry: " + (self.INITFILENAME if self.INITFILENAME is not None else "null"), self, "readAgain()", e2)
            raise Exception("LicenseInitInfo Read Error: " + (self.INITFILENAME if self.INITFILENAME is not None else "null"))
    

    def getFilePath(self):
        return self.filePath
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.AbDataInputStream import AbDataInputStream
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
# from org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
# from org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.crypt.DatabaseEncoder import DatabaseEncoder
# from org.allbinary.logic.system.security.crypt.WeakCrypt import WeakCrypt
# from org.allbinary.string.CommonLabels import CommonLabels


def _LicenseInitInfoUtil_instance():
    return LicenseInitInfoUtil()

lazy_static(LicenseInitInfoUtil, "instance", _LicenseInitInfoUtil_instance)

