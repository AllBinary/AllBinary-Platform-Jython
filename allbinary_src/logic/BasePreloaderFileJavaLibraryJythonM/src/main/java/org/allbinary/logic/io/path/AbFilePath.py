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
# package org.allbinary.logic.io.path

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.io.path.AbPath import AbPath


@java_inherited_overloads
class AbFilePath(AbPath):
    

    def __init__(self, aPath):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.io.path.PathUtil import PathUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(AbFilePath, self).__init__(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)
        pathData = AbPathData.getInstance()
        abPathUtil = PathUtil.getInstance()
        self.schema = self.getSchema(aPath)
        self.setName(pathData.getNameFromPath(aPath))
        self.setPath(abPathUtil.adjust(self.getPathFromPath(unicode(abPathUtil.removeNameFromPath(aPath)))))
# from org.allbinary.logic.string.StringUtil import StringUtil


