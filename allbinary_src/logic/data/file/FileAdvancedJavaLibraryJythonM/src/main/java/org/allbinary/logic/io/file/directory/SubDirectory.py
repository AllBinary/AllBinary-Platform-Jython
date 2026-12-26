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
# package org.allbinary.logic.io.file.directory

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SubDirectory(object):
    instance = None

    def _init_fields(self):
        self.directory = Directory.getInstance()
    

    @staticmethod
    def getInstance():
        return SubDirectory.instance
    

    def __init__(self):
        SubDirectory._init_fields(self)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(fileFilter="FileFilter", file="AbFile")
    def search_j2_1(self, fileFilter, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return (getattr(self.directory, "search_j3_1", self.directory.search) if type(self.directory).__name__ == "Directory" else self.directory.search)(fileFilter, file, True)
    

    @java_hints(file="AbFile")
    def search_j1(self, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return (getattr(self.directory, "search_j2_2", self.directory.search) if type(self.directory).__name__ == "Directory" else self.directory.search)(file, True)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(searchValue="str", file="AbFile")
    def search_j2_2(self, searchValue, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return (getattr(self.directory, "search_j3_2", self.directory.search) if type(self.directory).__name__ == "Directory" else self.directory.search)(searchValue, file, True)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(level="int", file="AbFile")
    def search_j2_3(self, level, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return (getattr(self.directory, "search_j3_3", self.directory.search) if type(self.directory).__name__ == "Directory" else self.directory.search)(level, file, True)

    def search(self, *args):
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "FileFilter" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbFile" for base in type(args[1]).__mro__)):
            return SubDirectory.__dict__["search_j2_1"].__get__(self, SubDirectory)(*args)
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or any(base.__name__ == "AbFile" for base in type(args[1]).__mro__)):
            return SubDirectory.__dict__["search_j2_2"].__get__(self, SubDirectory)(*args)
        if len(args) == 2:
            return SubDirectory.__dict__["search_j2_3"].__get__(self, SubDirectory)(*args)
        implementation = SubDirectory.__dict__.get("search_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, SubDirectory)(*args)
        return super(SubDirectory, self).search(*args)
    

    @staticmethod
    @java_hints(files="BasicArrayList")
    def toString(files):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        NEW_LINE = CommonSeps.getInstance().NEW_LINE
        size = files.size()
        for index in range(0, size):
            file = files.get(index)
            stringBuffer.append(file.getPath())
            stringBuffer.append(NEW_LINE)
        return unicode(stringBuffer)
# from java.io.FileFilter import FileFilter
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
from ab.org.allbinary.logic.io.file.directory.Directory import Directory


def _SubDirectory_instance():
    return SubDirectory()

lazy_static(SubDirectory, "instance", _SubDirectory_instance)

