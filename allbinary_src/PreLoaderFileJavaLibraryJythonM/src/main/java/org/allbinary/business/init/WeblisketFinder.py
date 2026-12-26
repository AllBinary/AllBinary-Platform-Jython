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
# package org.allbinary.business.init

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class WeblisketFinder(object):
    instance = None
    KEY = "installerdata.dat"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.subDirectory = SubDirectory.getInstance()
    

    @staticmethod
    def getInstance():
        return WeblisketFinder.instance
    

    def __init__(self):
        WeblisketFinder._init_fields(self)
    

    @java_hints(path="str")
    def findAll(self, path):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            self.logUtil.putF(self.commonStrings.START, self, "findAll")
            return (getattr(self.subDirectory, "search_j2_2", self.subDirectory.search) if type(self.subDirectory).__name__ == "SubDirectory" else self.subDirectory.search)(WeblisketFinder.KEY, AbFile.createAbFile(path))
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "findAll", e)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "findAll", e)
            return None
    

    @java_hints(file="AbFile")
    def getInstallationPath(self, file):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        try:
            filePath = file.getPath()
            end = filePath.find(WeblisketFinder.KEY)
            if end < 0:
                return None
            return java_substring(filePath, 0, end)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().PRELOADERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getInstallationPath", e)
            return None
    

    # throws Exception
    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringUtil = StringUtil.getInstance()
        vector = WeblisketFinder.getInstance().findAll(stringUtil.EMPTY_STRING)
        print(unicode(vector.size()))
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _WeblisketFinder_instance():
    return WeblisketFinder()

lazy_static(WeblisketFinder, "instance", _WeblisketFinder_instance)

