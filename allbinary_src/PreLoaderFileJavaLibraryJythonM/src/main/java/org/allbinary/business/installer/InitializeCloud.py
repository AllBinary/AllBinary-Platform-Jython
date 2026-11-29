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
# package org.allbinary.business.installer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide


class InitializeCloud(object):
    CLOUD = "cloud/"
    CLOUD_UPDATE = "cloudupdate/"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        InitializeCloud._init_fields(self)
    

    def initialize(self, cloud, overwriteNewer, overwriteAll, current, total):
        from ab.org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.AbIOSystem import AbIOSystem
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            if AbIOSystem.getInstance().isType("com.vobject.appengine.java.io"):
                stringBuffer = StringMaker()
                stringBuffer.append(URLGLOBALS.getWebappPath())
                stringBuffer.append(cloud)
                stringBuffer.append(PATH_GLOBALS.getInstance().DATA_PATH)
                path = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(URLGLOBALS.getWebappPath())
                realPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
                file = AbFile.createAbFileFromAbPath(path)
                fileBasicArrayList = Directory.getInstance().search(file, True)
                size = fileBasicArrayList.size()
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append("Searched: ")
                stringBuffer.append(path.toFileSystemString())
                stringBuffer.append(" BasicArrayList: ")
                stringBuffer.appendint(size)
                portion = int(size / total) + 1
                start = portion * current
                end = start + portion
                if end > size:
                    end = size
                stringBuffer.append(" Section: ")
                stringBuffer.appendint(start)
                stringBuffer.append(" - ")
                stringBuffer.appendint(end)
                self.logUtil.putF(unicode(stringBuffer), self, "initialize()")
                nextFile = None
                for index in range(start, end):
                    nextFile = fileBasicArrayList.get(index)
                    if java_predicate(nextFile, "isDirectory"):
                        pass
                    else:
                        FileUtil.getInstance().copyToCloud(nextFile, path, realPath, cloud, overwriteNewer, overwriteAll)
                self.logUtil.putF("Copied Files To Cloud", self, "initialize()")
            return True
        except Exception as e:
            self.logUtil.put("Unable to copy installer files into cloud", self, "initialize()", e)
            return False
# from org.allbinary.globals.PATH_GLOBALS import PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.AbIOSystem import AbIOSystem
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList


