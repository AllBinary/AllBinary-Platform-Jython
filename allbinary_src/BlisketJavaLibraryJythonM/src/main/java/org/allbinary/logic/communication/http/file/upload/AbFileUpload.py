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
# package org.allbinary.logic.communication.http.file.upload

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.apache.commons.fileupload.FileUpload import FileUpload


@java_inherited_overloads
class AbFileUpload(FileUpload):
    

    def __init__(self, fileItemFactory):
        from ab.org.apache.commons.fileupload.FileItemFactory import FileItemFactory
        super(AbFileUpload, self).__init__(fileItemFactory)
    

    # throws FileUploadException, IOException
    def getItemIterator(self, request):
        from ab.org.apache.commons.fileupload.FileItemIterator import FileItemIterator
        from ab.org.apache.commons.fileupload.FileUploadException import FileUploadException
        from ab.org.apache.commons.fileupload.servlet.ServletRequestContext import ServletRequestContext
        return java_super_call(super(AbFileUpload, self), "getItemIterator", ServletRequestContext(request))
# from java.io.IOException import IOException
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.apache.commons.fileupload.FileItemFactory import FileItemFactory
# from org.apache.commons.fileupload.FileItemIterator import FileItemIterator
# from org.apache.commons.fileupload.FileUploadException import FileUploadException
# from org.apache.commons.fileupload.servlet.ServletRequestContext import ServletRequestContext


