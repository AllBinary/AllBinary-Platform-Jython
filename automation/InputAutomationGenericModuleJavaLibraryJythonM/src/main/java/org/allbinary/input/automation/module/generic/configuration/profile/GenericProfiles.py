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
# package org.allbinary.input.automation.module.generic.configuration.profile

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.data.tree.dom.document.mapping.DomDocumentMappingInterface import DomDocumentMappingInterface


class GenericProfiles(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(DomNodeInterface, DomDocumentMappingInterface))
    DEFAULT_PROFILES_PATH = "./modules/configs/profiles/"
    DEFAULT_PROFILE_ACTIONS_PATH = None
    DEFAULT_FILE = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "hashMap" not in vars(self): self.hashMap = None
        if "profilesDefaultListModelHelper" not in vars(self): self.profilesDefaultListModelHelper = None
        if "fileName" not in vars(self): self.fileName = None
    

    @java_hints(fileName="str")
    def __init__(self, fileName):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfilesData import GenericProfilesData
        from ab.java.io.File import File
        from ab.java.io.FileInputStream import FileInputStream
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.allbinary.input.automation.module.DefaultListModelHelper import DefaultListModelHelper
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.NodeList import NodeList
        GenericProfiles._init_fields(self)
        self.fileName = fileName
        self.profilesDefaultListModelHelper = DefaultListModelHelper()
        self.hashMap = StdUtil.getInstance().createHashMap()
        if java_predicate(File(fileName), "isFile"):
            bytes = [0] * (100000)
            idFile = FileInputStream(fileName)
            length = idFile.read(bytes)
            data = java_new_string(bytes)
            endIndex = data.rfind('>')
            document = getattr(DomDocumentHelper, "create_j1_2", DomDocumentHelper.create)(java_substring(data, 0, (_jw if [_jw for _jw in (endIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
            nodeList = document.getElementsByTagName(GenericProfilesData.NAME)
            self.logUtil.putF("Number Of Profiles Specified: " + java_str(nodeList.getLength()), self, "Contructor")
            if nodeList is not None:
                self.initProfiles(nodeList.item(0))
            else:
                raise Exception((GenericProfileActionData.NAME if GenericProfileActionData.NAME is not None else "null") + " Name Node Node Children")
            self.logUtil.putF("Loaded: " + unicode(self.hashMap.size()) + " Configuration Profile Actions", self, "Contructor")
        else:
            self.logUtil.putF("No Generic Profile: " + (fileName if fileName is not None else "null"), self, "Contructor")
        self.getDefaultListModelHelper().initDefaultModelList()
    

    # throws Exception
    @java_hints(node="Node")
    def initProfiles(self, node):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileData import GenericProfileData
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        nodeList = node.getChildNodes()
        index = 0
        while index < nodeList.getLength():
            profileNameNode = nodeList.item(index)
            if java_compare_to(profileNameNode.getNodeName(), GenericProfileData.NAME) == 0:
                genericProfile = GenericProfile(profileNameNode)
                self.hashMap.put(genericProfile.getName(), genericProfile)
                self.getDefaultListModelHelper().add(genericProfile.getName())
            index += 1
    

    def getDefaultListModelHelper(self):
        from ab.org.allbinary.input.automation.module.DefaultListModelHelper import DefaultListModelHelper
        return self.profilesDefaultListModelHelper
    

    # throws Exception
    @java_hints(name="str")
    def get(self, name):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        genericProfile = self.hashMap.get(name)
        if genericProfile is None:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF("No Generic Profile Named: " + (name if name is not None else "null") + " availability was: " + java_str(self.hashMap), self, commonStrings.GET)
        return genericProfile
    

    # throws Exception
    @java_hints(name="str")
    def add(self, name):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
        self.hashMap.put(name, GenericProfile(name))
        self.getDefaultListModelHelper().add(name)
        self.getDefaultListModelHelper().initDefaultModelList()
        self.save()
    

    # throws Exception
    @java_hints(name="str")
    def remove(self, name):
        self.hashMap.remove(name)
        self.getDefaultListModelHelper().remove(name)
        self.getDefaultListModelHelper().initDefaultModelList()
        self.save()
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfilesData import GenericProfilesData
        from ab.java.util.Set import Set
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(GenericProfilesData.NAME)
        set = self.hashMap.keySet()
        nameArray = set.toArray()
        size = len(nameArray)
        for index in range(0, size):
            genericProfile = self.hashMap.get(nameArray[index])
            node.appendChild(genericProfile.toXmlNode(document))
        return node
    

    # throws Exception
    def toXmlDoc(self):
        from ab.org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        document = DomDocumentHelper.create()
        node = self.toXmlNode(document)
        document.appendChild(node)
        return document
    

    # throws Exception
    def save(self):
        from ab.java.io.DataOutputStream import DataOutputStream
        from ab.java.io.FileOutputStream import FileOutputStream
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        idFile = FileOutputStream(self.fileName)
        idOutData = DataOutputStream(idFile)
        documentString = XmlDocumentHelper.toString(self.toXmlDoc())
        idOutData.writeBytes(documentString)
# from java.io.DataOutputStream import DataOutputStream
# from java.io.File import File
# from java.io.FileInputStream import FileInputStream
# from java.io.FileOutputStream import FileOutputStream
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.data.tree.dom.document.DomDocumentHelper import DomDocumentHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.input.automation.module.DefaultListModelHelper import DefaultListModelHelper
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActionData import GenericProfileActionData
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


def _GenericProfiles_DEFAULT_PROFILE_ACTIONS_PATH():
    return (GenericProfiles.DEFAULT_PROFILES_PATH if GenericProfiles.DEFAULT_PROFILES_PATH is not None else "null") + "actions/"

lazy_static(GenericProfiles, "DEFAULT_PROFILE_ACTIONS_PATH", _GenericProfiles_DEFAULT_PROFILE_ACTIONS_PATH)

def _GenericProfiles_DEFAULT_FILE():
    return (GenericProfiles.DEFAULT_PROFILES_PATH if GenericProfiles.DEFAULT_PROFILES_PATH is not None else "null") + "profiles.xml"

lazy_static(GenericProfiles, "DEFAULT_FILE", _GenericProfiles_DEFAULT_FILE)

