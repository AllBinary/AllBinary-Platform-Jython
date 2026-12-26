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
# package org.allbinary.data.tree.dom

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface


class FileTableMapping(TableMappingInterface):

    def _init_fields(self):
        if "file" not in vars(self): self.file = None
    

    @java_hints(file="AbFile")
    def __init__(self, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        FileTableMapping._init_fields(self)
        self.file = file
    

    # throws Exception
    def getKey(self):
        return self.file.getPath()
    

    # throws Exception
    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        filePropertyVector = BasicArrayListD()
        filePropertyVector.add(self.file.getAbsolutePath())
        filePropertyVector.add(self.file.getCanonicalPath())
        filePropertyVector.add(self.file.getName())
        filePropertyVector.add(self.file.getParent())
        filePropertyVector.add(self.file.getPath())
        return filePropertyVector
    

    # throws Exception
    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.io.file.FileData import FileData
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.io.path.PathUtil import PathUtil
        filePropertyHashMap = StdUtil.getInstance().createHashMap()
        pathData = AbPathData.getInstance()
        pathUtil = PathUtil.getInstance()
        rootFileName = pathData.getNameFromPath(pathUtil.getWithoutExtension(self.file.getPath()))
        fileData = FileData.getInstance()
        filePropertyHashMap.put(fileData.ROOT_NAME, rootFileName)
        filePropertyHashMap.put(fileData.ISFILE, unicode(bool(java_predicate(self.file, "isFile"))))
        filePropertyHashMap.put(fileData.ISDIRECTORY, unicode(bool(java_predicate(self.file, "isDirectory"))))
        filePropertyHashMap.put(fileData.ISHIDDEN, unicode(bool(java_predicate(self.file, "isHidden"))))
        filePropertyHashMap.put(fileData.ISABSOLUTE, unicode(bool(java_predicate(self.file, "isAbsolute"))))
        filePropertyHashMap.put(fileData.ABSOLUTE_PATH, self.file.getAbsolutePath())
        filePropertyHashMap.put(fileData.CANONICAL_PATH, self.file.getCanonicalPath())
        filePropertyHashMap.put(fileData.NAME, self.file.getName())
        filePropertyHashMap.put(fileData.PARENT, self.file.getParent())
        filePropertyHashMap.put(fileData.PATH, self.file.getPath())
        return filePropertyHashMap
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileData import FileData
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.io.path.PathUtil import PathUtil


