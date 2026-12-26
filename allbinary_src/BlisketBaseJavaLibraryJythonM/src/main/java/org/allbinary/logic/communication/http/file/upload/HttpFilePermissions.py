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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class HttpFilePermissions(object):

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "file" not in vars(self): self.file = None
        self.userRoles = BasicArrayListD()
    

    @java_hints(fullPath="AbPath")
    def __init__(self, fullPath):
        from ab.org.allbinary.logic.communication.http.file.upload.FileUploadData import FileUploadData
        from ab.org.allbinary.business.user.role.BasicUserRoleFactory import BasicUserRoleFactory
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        HttpFilePermissions._init_fields(self)
        self.file = AbFile.createAbFileFromAbPath(AbPath(fullPath.toFileSystemString(), FileUploadData.getInstance().FILE))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
            self.logUtil.putF("Loading Privileges: " + (_js if [_js for _js in (fullPath.toFileSystemString(),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
        if java_predicate(self, "isFile"):
            self.userRoles.add(BasicUserRoleFactory.getInstance().ADMINISTRATOR)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
            self.logUtil.putF("User Roles: " + java_str(self.userRoles), self, self.commonStrings.CONSTRUCTOR)
    

    def isFile(self):
        return java_predicate(self.file, "isFile")
    

    def getUserRoles(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.userRoles
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.role.BasicUserRoleFactory import BasicUserRoleFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


