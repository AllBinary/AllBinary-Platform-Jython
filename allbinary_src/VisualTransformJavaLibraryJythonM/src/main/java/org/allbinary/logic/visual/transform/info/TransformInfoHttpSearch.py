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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttp import TransformInfoHttp


@java_inherited_overloads
class TransformInfoHttpSearch(TransformInfoHttp):
    

    def __init__(self, searchRequest):
        from ab.org.allbinary.logic.control.search.SearchRequest import SearchRequest
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(TransformInfoHttpSearch, self).__init__(searchRequest.getPropertiesHashMap(), searchRequest.getPageContext())
        if searchRequest.getStoreFront().getName() is not None:
            self.setStoreName(searchRequest.getStoreFront().getName())
        else:
            self.setStoreName(StringUtil.getInstance().EMPTY_STRING)
        dataFileName = searchRequest.getXslFile()
        self.setTemplateFile(dataFileName)
    

    # throws Exception
    def getPath(self):
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append(URLGLOBALS.getMainPath())
        stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH)
        stringBuffer.append(self.getStoreName())
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        return unicode(stringBuffer)
    

    # throws Exception
    def getTemplateFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbPath(self.getPath(), self.getTemplateFile())
    

    # throws Exception
    def getObjectConfigFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbPath(self.getPath(), self.getObjectConfigFile())
    

    # throws Exception
    def getDataFilePath(self):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return AbPath(self.getPath(), self.getDataFile())
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.control.search.SearchRequest import SearchRequest
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


