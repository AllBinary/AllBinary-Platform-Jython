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
# package org.allbinary.logic.io.file

from __future__ import absolute_import, division, print_function, unicode_literals



#Used to correct user input for paths
class FilePathUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def adjust(path):
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        abPathData = AbPathData.getInstance()
        stringValidationUtil = StringValidationUtil.getInstance()
        filePathData = FilePathData.getInstance()
        if stringValidationUtil.isEmpty(path):
            return filePathData.PATH_START
        path = path.replace(abPathData.SEPARATORCHAR, filePathData.SEPARATORCHAR)
        return path
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil


