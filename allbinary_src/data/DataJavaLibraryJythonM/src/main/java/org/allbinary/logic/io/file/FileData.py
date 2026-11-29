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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "FILE_NAME"
        self.ISFILE = "FILE_ISFILE"
        self.ISDIRECTORY = "FILE_ISDIRECTORY"
        self.ISHIDDEN = "FILE_ISHIDDEN"
        self.ISABSOLUTE = "FILE_ISABSOLUTE"
        self.ROOT_NAME = "FILE_ROOT_NAME"
        self.PATH = "FILE_PATH"
        self.ABSOLUTE_PATH = "FILE_ABSOLUTE_PATH"
        self.CANONICAL_PATH = "FILE_CANONICAL_PATH"
        self.PARENT = "FILE_PARENT"
        self.MINLEN = 1
        self.MAXLEN = 120
        self.MAXIMAGEFILESIZE = 1048576
        self.MINIMAGEFILESIZE = 32
        self.MAXDOWNLOADABLEFILESIZE = 1048576 * 20
        self.MINDOWNLOADABLEFILESIZE = 1
    

    @staticmethod
    def getInstance():
        return FileData.instance
    

    def __init__(self):
        FileData._init_fields(self)


def _FileData_instance():
    return FileData()

lazy_static(FileData, "instance", _FileData_instance)

