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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InstallerInfo(object):
    instance = None
    INITFILENAME = "installerdata.dat"
    PACKAGE = None
    userName = None
    password = None
    hasRead = False
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        InstallerInfo._init_fields(self)
    

    # throws Exception
    def write(self):
        with self._lock:
            return InstallerInfo.__dict__["_write_unlocked"].__get__(self, InstallerInfo)()

    def _write_unlocked(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.system.security.crypt.DatabaseEncoder import DatabaseEncoder
        from ab.org.allbinary.logic.system.security.crypt.WeakCrypt import WeakCrypt
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        FILEABPATH = AbPath((_js if [_js for _js in (URLGLOBALS.getMainPath(),)][0] is not None else "null") + (InstallerInfo.PACKAGE if InstallerInfo.PACKAGE is not None else "null"), InstallerInfo.INITFILENAME)
        try:
            newFile = AbFile.createAbFileFromAbPath(FILEABPATH)
            newFile.createNewFile()
            dataOutputStream = DataOutputStreamFactory.getInstance().getInstanceForAbFile(newFile)
            cryptedUserName = java_get_bytes(WeakCrypt(1).encrypt(self.getUserName()))
            cryptedPassword = java_get_bytes(WeakCrypt(2).encrypt(self.getPassword()))
            dataOutputStream.writeUTF(DatabaseEncoder.encode(cryptedUserName))
            dataOutputStream.writeUTF(DatabaseEncoder.encode(cryptedPassword))
            InstallerInfo.hasRead = False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                self.logUtil.putF("Failed", self, "write")
            raise e
    

    # throws Exception
    def read(self):
        with self._lock:
            return InstallerInfo.__dict__["_read_unlocked"].__get__(self, InstallerInfo)()

    def _read_unlocked(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.AbDataInputStream import AbDataInputStream
        from ab.org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.system.security.crypt.DatabaseEncoder import DatabaseEncoder
        from ab.org.allbinary.logic.system.security.crypt.WeakCrypt import WeakCrypt
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        FILEABPATH = AbPath((_js if [_js for _js in (URLGLOBALS.getMainPath(),)][0] is not None else "null") + (InstallerInfo.PACKAGE if InstallerInfo.PACKAGE is not None else "null"), InstallerInfo.INITFILENAME)
        try:
            file = AbFile.createAbFileFromAbPath(FILEABPATH)
            if java_predicate(file, "isFile"):
                iFile = AbFileLocalInputStream(file)
                iData = AbDataInputStream(iFile)
                decryptedUserName = java_new_string(DatabaseEncoder.decode(iData.readUTF()))
                decryptedPassword = java_new_string(DatabaseEncoder.decode(iData.readUTF()))
                self.setUserName(WeakCrypt(1).decrypt(decryptedUserName))
                self.setPassword(WeakCrypt(2).decrypt(decryptedPassword))
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
                    self.logUtil.putF("Not a File - Failed Loading: " + (_js if [_js for _js in (unicode(FILEABPATH),)][0] is not None else "null"), self, "read")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                self.logUtil.putF("Failed", self, "read")
    

    @staticmethod
    @java_hints(value="bool")
    def setHasRead(value):
        with InstallerInfo._lock:
            return InstallerInfo._setHasRead_unlocked(value)

    @staticmethod
    @java_hints(value="bool")
    def _setHasRead_unlocked(value):
        InstallerInfo.hasRead = value
    

    @java_hints(userName="str")
    def setUserName(self, userName):
        InstallerInfo.userName = userName
    

    @java_hints(password="str")
    def setPassword(self, password):
        InstallerInfo.password = password
    

    # throws Exception
    def updateIfNeeded(self):
        with self._lock:
            return InstallerInfo.__dict__["_updateIfNeeded_unlocked"].__get__(self, InstallerInfo)()

    def _updateIfNeeded_unlocked(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if not (InstallerInfo.hasRead):
            InstallerInfo.hasRead = True
            self.read()
            if InstallerInfo.userName is None or InstallerInfo.password is None:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
                    self.logUtil.putF("Failed", self, "updateIfNeeded")
    

    # throws Exception
    def getUserName(self):
        self.updateIfNeeded()
        return InstallerInfo.userName
    

    # throws Exception
    def getPassword(self):
        self.updateIfNeeded()
        return InstallerInfo.password
    

    # throws Exception
    @java_hints(userName="str", password="str")
    def isValid(self, userName, password):
        self.updateIfNeeded()
        if InstallerInfo.userName is not None and java_compare_to(InstallerInfo.userName, userName) == 0 and InstallerInfo.password is not None and java_compare_to(InstallerInfo.password, password) == 0:
            return True
        return False
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.AbDataInputStream import AbDataInputStream
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.AbFileLocalInputStream import AbFileLocalInputStream
# from org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.crypt.DatabaseEncoder import DatabaseEncoder
# from org.allbinary.logic.system.security.crypt.WeakCrypt import WeakCrypt
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _InstallerInfo_instance():
    return InstallerInfo()

lazy_static(InstallerInfo, "instance", _InstallerInfo_instance)

def _InstallerInfo_PACKAGE():
    from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
    return PATH_GLOBALS.getInstance().INIT_PATH

lazy_static(InstallerInfo, "PACKAGE", _InstallerInfo_PACKAGE)

def _InstallerInfo_userName():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return StringUtil.getInstance().EMPTY_STRING

lazy_static(InstallerInfo, "userName", _InstallerInfo_userName)

def _InstallerInfo_password():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return StringUtil.getInstance().EMPTY_STRING

lazy_static(InstallerInfo, "password", _InstallerInfo_password)

