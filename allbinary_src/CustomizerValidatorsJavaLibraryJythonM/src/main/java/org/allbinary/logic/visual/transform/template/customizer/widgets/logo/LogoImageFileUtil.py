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
# package org.allbinary.logic.visual.transform.template.customizer.widgets.logo

from __future__ import absolute_import, division, print_function, unicode_literals



class LogoImageFileUtil(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        self.directory = Directory.getInstance()
        if "fileName" not in vars(self): self.fileName = None
        if "imageFileAbPath" not in vars(self): self.imageFileAbPath = None
    

    def __init__(self, imageAbPath, imageFile):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        LogoImageFileUtil._init_fields(self)
        self.fileName = imageFile
        self.imageFileAbPath = imageAbPath
    

    # throws Exception
    def saveFiles(self, fileItem):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        if self.fileName is None:
            raise Exception("Image File Name Was Null")
        if not (self.directory.create(self.imageFileAbPath)):
            raise Exception("Unable to save file to non creatable directory")
        originalImageFile = AbFile.createAbFile(unicode(self.imageFileAbPath) + self.fileName)
        originalImageFile.createNewFile()
        FileUtil.getInstance().write(ByteArrayInputStream(fileItem.get()), originalImageFile)
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.apache.commons.fileupload.FileItem import FileItem


