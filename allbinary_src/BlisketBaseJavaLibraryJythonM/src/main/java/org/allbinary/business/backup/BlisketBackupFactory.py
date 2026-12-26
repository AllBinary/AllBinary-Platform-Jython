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
# package org.allbinary.business.backup

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BlisketBackupFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.stringUtil = StringUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.directory = Directory.getInstance()

    def __init__(self):
        BlisketBackupFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BlisketBackupFactory.instance
    

    # throws Exception
    @java_hints(pathString="str")
    def getFileBasicArrayList(self, pathString):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        path = AbPath(pathString, self.stringUtil.EMPTY_STRING)
        file = AbFile.createAbFileFromAbPath(path)
        return (getattr(self.directory, "search_j2_2", self.directory.search) if type(self.directory).__name__ == "Directory" else self.directory.search)(file, True)
    

    def backup_j0(self):
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            self.logUtil.putF(self.commonStrings.START, self, "backup()")
            stringBuffer = StringMaker()
            stringBuffer.append(URLGLOBALS.getWebappPath())
            stringBuffer.append(PATH_GLOBALS.getInstance().BACKUP_PATH)
            backupPath = unicode(stringBuffer)
            path = AbPath(backupPath, self.stringUtil.EMPTY_STRING)
            fileBasicArrayList = self.getFileBasicArrayList(backupPath)
            self.backup(fileBasicArrayList, (_js if [_js for _js in (path.toFileSystemString(),)][0] is not None else "null") + "backup.zip")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "backup()", e)
    

    def backupViews(self):
        from ab.org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntity import StoreFrontsEntity
        from ab.org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntityFactory import StoreFrontsEntityFactory
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            self.logUtil.putF(self.commonStrings.START, self, "backupViews()")
            stringBuffer = StringMaker()
            stringBuffer.append(URLGLOBALS.getWebappPath())
            stringBuffer.append(PATH_GLOBALS.getInstance().BACKUP_PATH)
            backupPath = unicode(stringBuffer)
            path = AbPath(backupPath, self.stringUtil.EMPTY_STRING)
            fileBasicArrayList = BasicArrayListD()
            storeFrontsEntity = StoreFrontsEntityFactory.getInstance().getStoreFrontsEntityInstance()
            storeFrontNamesBasicArrayList = storeFrontsEntity.getStoreFrontNames()
            size = storeFrontNamesBasicArrayList.size()
            nextStore = None
            viewsPath = None
            for index in range(0, size):
                nextStore = storeFrontNamesBasicArrayList.get(index)
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(URLGLOBALS.getWebappPath())
                stringBuffer.append(PATH_GLOBALS.getInstance().VIEWS_PATH)
                stringBuffer.append(nextStore)
                viewsPath = unicode(stringBuffer)
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append("Backup Store Views: ")
                stringBuffer.append(nextStore)
                stringBuffer.append(" from: ")
                stringBuffer.append(viewsPath)
                PreLogUtil.put(unicode(stringBuffer), self, "backupViews()")
                fileBasicArrayList.addAllList(self.getFileBasicArrayList(viewsPath))
            self.backup(fileBasicArrayList, (_js if [_js for _js in (path.toFileSystemString(),)][0] is not None else "null") + "backupViews.zip")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "backupViews()", e)
    

    def backupResources(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntity import StoreFrontsEntity
        from ab.org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntityFactory import StoreFrontsEntityFactory
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            self.logUtil.putF(self.commonStrings.START, self, "backupResources()")
            stringBuffer = StringMaker()
            stringBuffer.append(URLGLOBALS.getWebappPath())
            stringBuffer.append(PATH_GLOBALS.getInstance().BACKUP_PATH)
            backupPath = unicode(stringBuffer)
            path = AbPath(backupPath, self.stringUtil.EMPTY_STRING)
            fileBasicArrayList = BasicArrayListD()
            storeFrontsEntity = StoreFrontsEntityFactory.getInstance().getStoreFrontsEntityInstance()
            storeFrontNamesBasicArrayList = storeFrontsEntity.getStoreFrontNames()
            size = storeFrontNamesBasicArrayList.size()
            nextStore = None
            storeFrontInterface = None
            resourcesPath = None
            for index in range(0, size):
                nextStore = storeFrontNamesBasicArrayList.get(index)
                storeFrontInterface = storeFrontsEntity.getStoreFrontInterface(nextStore)
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(URLGLOBALS.getWebappPath())
                stringBuffer.append(storeFrontInterface.getCurrentHostNamePath())
                stringBuffer.append(storeFrontInterface.getCategoryPath())
                resourcesPath = unicode(stringBuffer)
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append("Backup Store Resrouces: ")
                stringBuffer.append(nextStore)
                stringBuffer.append(" from: ")
                stringBuffer.append(resourcesPath)
                PreLogUtil.put(unicode(stringBuffer), self, "backupResources()")
                fileBasicArrayList.addAllList(self.getFileBasicArrayList(resourcesPath))
            self.backup(fileBasicArrayList, (_js if [_js for _js in (path.toFileSystemString(),)][0] is not None else "null") + "backupResources.zip")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "backupResources()", e)
    

    def backupJsps(self):
        from ab.org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntity import StoreFrontsEntity
        from ab.org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntityFactory import StoreFrontsEntityFactory
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        try:
            self.logUtil.putF(self.commonStrings.START, self, "backupJsps()")
            stringBuffer = StringMaker()
            stringBuffer.append(URLGLOBALS.getWebappPath())
            stringBuffer.append(PATH_GLOBALS.getInstance().BACKUP_PATH)
            backupPath = unicode(stringBuffer)
            path = AbPath(backupPath, self.stringUtil.EMPTY_STRING)
            fileBasicArrayList = BasicArrayListD()
            storeFrontsEntity = StoreFrontsEntityFactory.getInstance().getStoreFrontsEntityInstance()
            storeFrontNamesBasicArrayList = storeFrontsEntity.getStoreFrontNames()
            size = storeFrontNamesBasicArrayList.size()
            nextStore = None
            for index in range(0, size):
                nextStore = storeFrontNamesBasicArrayList.get(index)
                PreLogUtil.put("Backup Store Jsps: " + (nextStore if nextStore is not None else "null"), self, "backupJsps()")
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(URLGLOBALS.getWebappPath())
                stringBuffer.append(nextStore)
                fileBasicArrayList.addAllList(self.getFileBasicArrayList(unicode(stringBuffer)))
            self.backup(fileBasicArrayList, (_js if [_js for _js in (path.toFileSystemString(),)][0] is not None else "null") + "backupJsps.zip")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "backupJsps()", e)
    

    @java_hints(fileBasicArrayList="BasicArrayList", zipFile="str")
    def backup_j2(self, fileBasicArrayList, zipFile):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.io.file.zip.ZipFileUtil import ZipFileUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            stringBuffer = StringMaker()
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append("ZipFile: ")
            stringBuffer.append(zipFile)
            stringBuffer.append(" BasicArrayList: ")
            stringBuffer.appendint(fileBasicArrayList.size())
            PreLogUtil.put("Creating Backup Zip File: " + (_js if [_js for _js in (unicode(stringBuffer),)][0] is not None else "null"), self, "backup()")
            ZipFileUtil.getInstance().create(zipFile, fileBasicArrayList)
            self.logUtil.putF("Created Backup Zip File", self, "backup()")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "backup()", e)

    def backup(self, *args):
        implementation = BlisketBackupFactory.__dict__.get("backup_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, BlisketBackupFactory)(*args)
        return super(BlisketBackupFactory, self).backup(*args)
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntity import StoreFrontsEntity
# from org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntityFactory import StoreFrontsEntityFactory
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.file.zip.ZipFileUtil import ZipFileUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _BlisketBackupFactory_instance():
    return BlisketBackupFactory()

lazy_static(BlisketBackupFactory, "instance", _BlisketBackupFactory_instance)

