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
# package org.allbinary.business.init.db

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo


@java_inherited_overloads
class DbInitInfo(DbConnectionInfo):
    def _java_defaults(self):
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("directory", None)
        vars(self).setdefault("httpData", None)
        vars(self).setdefault("GET_URL", None)
        vars(self).setdefault("PACKAGE", None)
        vars(self).setdefault("initFileName", None)
        vars(self).setdefault("hasRead", False)

    def _init_fields(self):
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.logic.communication.http.HttpData import HttpData
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.directory = Directory.getInstance()
        self.httpData = HttpData.getInstance()
        self.GET_URL = "getUrl"
        self.PACKAGE = FREEBLISKET_PATH_GLOBALS.getInstance().DBINITPATH
        if "initFileName" not in vars(self): self.initFileName = None
        self.hasRead = False
    

    @java_hints(initFileName="str", read="bool")
    def __init__(self, initFileName, read):
        DbInitInfo._java_defaults(self)
        super(DbInitInfo, self).__init__()
        DbInitInfo._init_fields(self)
        self.initFileName = initFileName
        if read:
            self.updateIfNeeded()
        else:
            self.setHasRead(True)
    

    def getUrl(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        url = java_super_call(super(DbInitInfo, self), "getUrl")
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
            PreLogUtil.put((self.httpData.URL_LABEL if self.httpData.URL_LABEL is not None else "null") + (url if url is not None else "null"), self, self.GET_URL)
        return url
    

    # throws Exception
    def write(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.crypt.DatabaseEncoder import DatabaseEncoder
        from ab.org.allbinary.logic.system.security.crypt.WeakCrypt import WeakCrypt
        PATH = AbPath((_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null") + (self.PACKAGE if self.PACKAGE is not None else "null"), StringUtil.getInstance().EMPTY_STRING)
        (getattr(self.directory, "create_j1_1", self.directory.create) if type(self.directory).__name__ == "Directory" else self.directory.create)(PATH)
        FILEABPATH = AbPath((_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null") + (self.PACKAGE if self.PACKAGE is not None else "null"), self.initFileName)
        try:
            newFile = AbFile.createAbFileFromAbPath(FILEABPATH)
            newFile.createNewFile()
            dataOutputStream = DataOutputStreamFactory.getInstance().getInstanceForAbFile(newFile)
            try:
                cryptedJdbcDriver = java_get_bytes(WeakCrypt(1).encrypt(self.getJdbcDriver()))
                cryptedName = java_get_bytes(WeakCrypt(2).encrypt(self.getName()))
                cryptedUserName = java_get_bytes(WeakCrypt(3).encrypt(self.getUserName()))
                cryptedPassword = java_get_bytes(WeakCrypt(4).encrypt(self.getPassword()))
                cryptedSchema = java_get_bytes(WeakCrypt(5).encrypt(self.getSchema()))
                cryptedServer = java_get_bytes(WeakCrypt(6).encrypt(self.getServer()))
                cryptedPort = java_get_bytes(WeakCrypt(7).encrypt(self.getPort()))
                dataOutputStream.writeUTF(DatabaseEncoder.encode(cryptedJdbcDriver))
                dataOutputStream.writeUTF(DatabaseEncoder.encode(cryptedName))
                dataOutputStream.writeUTF(DatabaseEncoder.encode(cryptedUserName))
                dataOutputStream.writeUTF(DatabaseEncoder.encode(cryptedPassword))
                dataOutputStream.writeUTF(DatabaseEncoder.encode(cryptedSchema))
                dataOutputStream.writeUTF(DatabaseEncoder.encode(cryptedServer))
                dataOutputStream.writeUTF(DatabaseEncoder.encode(cryptedPort))
                self.hasRead = False
            finally:
                StreamUtil.getInstance().close(dataOutputStream)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE("Failed Write: " + (_js if [_js for _js in (unicode(FILEABPATH),)][0] is not None else "null"), self, "write", e)
    

    # throws Exception
    def load(self):
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.io.AbDataInputStream import AbDataInputStream
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.crypt.DatabaseEncoder import DatabaseEncoder
        from ab.org.allbinary.logic.system.security.crypt.WeakCrypt import WeakCrypt
        FILEABPATH = AbPath((_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null") + (self.PACKAGE if self.PACKAGE is not None else "null"), self.initFileName)
        try:
            file = AbFile.createAbFileFromAbPath(FILEABPATH)
            if java_predicate(file, "isFile"):
                iFile = AbFileInputStream.createFromAbFile(file)
                iData = AbDataInputStream(iFile)
                try:
                    decryptedJdbcDriver = java_new_string(DatabaseEncoder.decode(iData.readUTF()))
                    decryptedName = java_new_string(DatabaseEncoder.decode(iData.readUTF()))
                    decryptedUserName = java_new_string(DatabaseEncoder.decode(iData.readUTF()))
                    decryptedPassword = java_new_string(DatabaseEncoder.decode(iData.readUTF()))
                    decryptedSchema = java_new_string(DatabaseEncoder.decode(iData.readUTF()))
                    decryptedServer = java_new_string(DatabaseEncoder.decode(iData.readUTF()))
                    decryptedPort = java_new_string(DatabaseEncoder.decode(iData.readUTF()))
                    self.setJdbcDriver(WeakCrypt(1).decrypt(decryptedJdbcDriver))
                    self.setName(WeakCrypt(2).decrypt(decryptedName))
                    self.setUserName(WeakCrypt(3).decrypt(decryptedUserName))
                    self.setPassword(WeakCrypt(4).decrypt(decryptedPassword))
                    self.setSchema(WeakCrypt(5).decrypt(decryptedSchema))
                    self.setServer(WeakCrypt(6).decrypt(decryptedServer))
                    self.setPort(WeakCrypt(7).decrypt(decryptedPort))
                    stringUtil = StringUtil.getInstance()
                finally:
                    StreamUtil.getInstance().close(iData)
            else:
                self.hasRead = False
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
                    PreLogUtil.put("Not a File - Failed Loading: " + (_js if [_js for _js in (unicode(FILEABPATH),)][0] is not None else "null"), self, self.commonStrings.LOAD)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE("Failed Loading: " + (_js if [_js for _js in (unicode(FILEABPATH),)][0] is not None else "null"), self, self.commonStrings.LOAD, e)
    

    @java_hints(value="bool")
    def setHasRead(self, value):
        self.hasRead = value
    

    def updateIfNeeded(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if not (self.hasRead):
                self.hasRead = True
                self.load()
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, "updateIfNeeded", e)
    

    def getName(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        self.updateIfNeeded()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
            PreLogUtil.put("Name: " + (_js if [_js for _js in (java_super_call(super(DbInitInfo, self), "getName"),)][0] is not None else "null"), self, "getName")
        return java_super_call(super(DbInitInfo, self), "getName")
    

    def getUserName(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        self.updateIfNeeded()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADER):
            PreLogUtil.put("Name: " + java_str(java_super_call(super(DbInitInfo, self), "getUserName")), self, "getUserName")
        return java_super_call(super(DbInitInfo, self), "getUserName")
    

    def getPassword(self):
        self.updateIfNeeded()
        return java_super_call(super(DbInitInfo, self), "getPassword")
    

    def getSchema(self):
        self.updateIfNeeded()
        return java_super_call(super(DbInitInfo, self), "getSchema")
    

    def getServer(self):
        self.updateIfNeeded()
        return java_super_call(super(DbInitInfo, self), "getServer")
    

    def getPort(self):
        self.updateIfNeeded()
        return java_super_call(super(DbInitInfo, self), "getPort")
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.http.HttpData import HttpData
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.io.AbDataInputStream import AbDataInputStream
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
# from org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.crypt.DatabaseEncoder import DatabaseEncoder
# from org.allbinary.logic.system.security.crypt.WeakCrypt import WeakCrypt
# from org.allbinary.string.CommonStrings import CommonStrings


