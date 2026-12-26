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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class LogoImageFileUtil(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        self.directory = Directory.getInstance()
        if "fileName" not in vars(self): self.fileName = None
        if "imageFileAbPath" not in vars(self): self.imageFileAbPath = None
    

    @java_hints(imageAbPath="AbPath", imageFile="str")
    def __init__(self, imageAbPath, imageFile):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        LogoImageFileUtil._init_fields(self)
        self.fileName = imageFile
        self.imageFileAbPath = imageAbPath
    

    # throws Exception
    @java_hints(fileItem="FileItem")
    def saveFiles(self, fileItem):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        if self.fileName is None:
            raise Exception("Image File Name Was Null")
        if not ((getattr(self.directory, "create_j1_1", self.directory.create) if type(self.directory).__name__ == "Directory" else self.directory.create)(self.imageFileAbPath)):
            raise Exception("Unable to save file to non creatable directory")
        originalImageFile = AbFile.createAbFile((_js if [_js for _js in (unicode(self.imageFileAbPath),)][0] is not None else "null") + (self.fileName if self.fileName is not None else "null"))
        originalImageFile.createNewFile()
        FileUtil.getInstance().write(ByteArrayInputStream(fileItem.get()), originalImageFile)
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.apache.commons.fileupload.FileItem import FileItem


