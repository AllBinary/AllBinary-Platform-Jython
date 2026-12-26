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
# package org.allbinary.business.user.modules.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class UserConfigurationInterfaceFactory(object):
    configurationName = "DefaultUserConfiguration"
    

    def __init__(self):
        pass
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(document="Document")
    def getInstance_j1_1(document):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationData import UserConfigurationData
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationView import UserConfigurationView
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        configurationNode = DomSearchHelper.getNode(UserConfigurationData.NAME, document.getChildNodes())
        return UserConfigurationView(configurationNode).getUserConfigurationInterface()
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(userRole="UserRole")
    def getInstance_j1_2(userRole):
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationData import UserConfigurationData
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationData import UserConfigurationData
        from ab.org.allbinary.business.user.modules.configuration.UserConfigurationData import UserConfigurationData
        from ab.org.allbinary.business.user.role.UserRole import UserRole
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.w3c.dom.Document import Document
        abPath = AbPath((_js if [_js for _js in (URLGLOBALS.getMainPath(),)][0] is not None else "null") + (_js if [_js for _js in (FREEBLISKET_PATH_GLOBALS.getInstance().USERCONFIGURATIONPATH,)][0] is not None else "null"), (UserConfigurationInterfaceFactory.configurationName if UserConfigurationInterfaceFactory.configurationName is not None else "null") + (_js if [_js for _js in (unicode(userRole),)][0] is not None else "null") + (_js if [_js for _js in (AbPathData.getInstance().EXTENSION_SEP,)][0] is not None else "null") + (UserConfigurationData.UNCRYPTED_EXTENSION if UserConfigurationData.UNCRYPTED_EXTENSION is not None else "null"))
        documentString = CryptFileReader(UserConfigurationData.UNCRYPTED_EXTENSION, UserConfigurationData.ENCRYPTED_EXTENSION).get(abPath)
        document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(documentString)
        return getattr(UserConfigurationInterfaceFactory, "getInstance_j1_1", UserConfigurationInterfaceFactory.getInstance)(document)
    

    # throws Exception
    @staticmethod
    def getInstance_j0():
        from ab.org.allbinary.business.user.modules.configuration.UserConfiguration import UserConfiguration
        return UserConfiguration()

    @staticmethod
    def getInstance(*args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)):
            return UserConfigurationInterfaceFactory.getInstance_j1_1(*args)
        if len(args) == 1:
            return UserConfigurationInterfaceFactory.getInstance_j1_2(*args)
        return getattr(UserConfigurationInterfaceFactory, "getInstance_j" + unicode(len(args)))(*args)
# from org.allbinary.business.user.role.UserRole import UserRole
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.control.crypt.file.CryptFileReader import CryptFileReader
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


