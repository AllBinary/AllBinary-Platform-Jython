# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class TrackedStrings(object):
    instance = None

    def _init_fields(self):
        self.TARGET_PATH_WINDOWS = "\\target\\"
        self.TARGET_PATH_UNIX = "/target/"
        self.HTML_TEMP = "HTMLTemp"
        self.APPLICATION = "Application"
        self.APP = "\\app"
        self.GIT_COMMAND = "git"
        self.CHANGE_DIRECTORY_OPTION = "-C"
        self.LIST_FILES_COMMAND = "ls-files"
        self.ERROR_UNMATCH_OPTION = "--error-unmatch"
        self.PATHSPEC_SEPARATOR = "--"
        self.SEP_BY_NULL_CHAR_INSTEAD_OF_NEW_LINE = "-z"

    def __init__(self):
        TrackedStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return TrackedStrings.instance


def _TrackedStrings_instance():
    return TrackedStrings()

lazy_static(TrackedStrings, "instance", _TrackedStrings_instance)

