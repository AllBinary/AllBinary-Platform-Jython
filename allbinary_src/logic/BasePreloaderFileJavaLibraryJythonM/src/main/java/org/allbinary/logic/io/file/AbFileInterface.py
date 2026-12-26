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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class AbFileInterface(object):
    

    def canRead(self):
        raise NotImplementedError()
    

    def canWrite(self):
        raise NotImplementedError()
    

    # throws IOException
    def createNewFile(self):
        raise NotImplementedError()
    

    # throws IOException
    def delete(self):
        raise NotImplementedError()
    

    def deleteOnExit(self):
        raise NotImplementedError()
    

    def exists(self):
        raise NotImplementedError()
    

    def getAbsolutePath(self):
        raise NotImplementedError()
    

    # throws IOException
    def getCanonicalPath(self):
        raise NotImplementedError()
    

    def getParent(self):
        raise NotImplementedError()
    

    def getPath(self):
        raise NotImplementedError()
    

    def isAbsolute(self):
        raise NotImplementedError()
    

    def isDirectory(self):
        raise NotImplementedError()
    

    def isFile(self):
        raise NotImplementedError()
    

    def isHidden(self):
        raise NotImplementedError()
    

    def lastModified(self):
        raise NotImplementedError()
    

    def length(self):
        raise NotImplementedError()
    

    def list_(self):
        raise NotImplementedError()
    

    @java_hints(filter="FilenameFilter")
    def listWithFilter(self, filter):
        from ab.java.io.FilenameFilter import FilenameFilter
        raise NotImplementedError()
    

    def mkdir(self):
        raise NotImplementedError()
    

    def mkdirs(self):
        raise NotImplementedError()
    

    @java_hints(time="long")
    def setLastModified(self, time):
        raise NotImplementedError()
    

    def setReadOnly(self):
        raise NotImplementedError()
    

    def toString(self):
        raise NotImplementedError()

    def __str__(self):
        return self.toString()
    

    def toURI(self):
        raise NotImplementedError()
# from java.io.FilenameFilter import FilenameFilter
# from java.io.IOException import IOException
# from java.net.URI import URI


