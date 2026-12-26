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
# package org.allbinary.business.user.address

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class StreetAddress(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "id" not in vars(self): self.id = None
        if "name" not in vars(self): self.name = None
        if "street" not in vars(self): self.street = None
        if "city" not in vars(self): self.city = None
        if "state" not in vars(self): self.state = None
        if "code" not in vars(self): self.code = None
        if "country" not in vars(self): self.country = None
        self.isDefault_field = False

    def __init__(self, *args):
        if len(args) == 0:
            StreetAddress._constructor0(self, *args)
        elif len(args) == 1:
            StreetAddress.__jconstructor1(self, *args)
        elif len(args) == 6:
            StreetAddress._constructor6(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            StreetAddress._constructor1_1(self, *args)
        elif True and (args[0] is None or any(base.__name__ == "StreetAddress" for base in type(args[0]).__mro__)):
            StreetAddress._constructor1_2(self, *args)
        elif True and (args[0] is None or any(base.__name__ == "HttpServletRequest" for base in type(args[0]).__mro__)):
            StreetAddress._constructor1_3(self, *args)
        else:
            StreetAddress._constructor1_4(self, *args)
    

    def _constructor0(self):
        StreetAddress._init_fields(self)
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        StreetAddress._init_fields(self)
        nameNode = DomSearchHelper.getNode(StreetAddressData.NAME, node.getChildNodes())
        self.name = DomNodeHelper.getTextNodeValue(nameNode)
        streetNode = DomSearchHelper.getNode(StreetAddressData.STREET, node.getChildNodes())
        self.street = DomNodeHelper.getTextNodeValue(streetNode)
        cityNode = DomSearchHelper.getNode(StreetAddressData.CITY, node.getChildNodes())
        self.city = DomNodeHelper.getTextNodeValue(cityNode)
        stateNode = DomSearchHelper.getNode(StreetAddressData.STATE, node.getChildNodes())
        self.state = DomNodeHelper.getTextNodeValue(stateNode)
        codeNode = DomSearchHelper.getNode(StreetAddressData.CODE, node.getChildNodes())
        self.code = DomNodeHelper.getTextNodeValue(codeNode)
        countryNode = DomSearchHelper.getNode(StreetAddressData.COUNTRY, node.getChildNodes())
        self.country = DomNodeHelper.getTextNodeValue(countryNode)
        self.log()
    

    @java_hints(streetAddress="StreetAddress")
    def _constructor1_2(self, streetAddress):
        StreetAddress._init_fields(self)
        self.id = streetAddress.getId()
        self.name = streetAddress.getName()
        self.street = streetAddress.getStreet()
        self.city = streetAddress.getCity()
        self.state = streetAddress.getState()
        self.code = streetAddress.getCode()
        self.country = streetAddress.getCountry()
        self.isDefault_field = java_predicate(streetAddress, "isDefault")
        self.log()
    

    @java_hints(request="HttpServletRequest")
    def _constructor1_3(self, request):
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        StreetAddress._init_fields(self)
        self.setId(request.getParameter(StreetAddressData.ID))
        self.setName(request.getParameter(StreetAddressData.NAME))
        self.setStreet(request.getParameter(StreetAddressData.STREET))
        self.setCity(request.getParameter(StreetAddressData.CITY))
        self.setState(request.getParameter(StreetAddressData.STATE))
        self.setCode(request.getParameter(StreetAddressData.CODE))
        self.setCountry(request.getParameter(StreetAddressData.COUNTRY))
        self.log()
    

    @java_hints(name="str", street="str", city="str", state="str", code="str", country="str")
    def _constructor6(self, name, street, city, state, code, country):
        StreetAddress._init_fields(self)
        self.name = name
        self.street = street
        self.city = city
        self.state = state
        self.code = code
        self.country = country
        self.log()
    

    @java_hints(address="HashMap")
    def _constructor1_4(self, address):
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.java.util.HashMap import HashMap
        StreetAddress._init_fields(self)
        self.id = address.get(StreetAddressData.ID)
        self.name = address.get(StreetAddressData.NAME)
        self.street = address.get(StreetAddressData.STREET)
        self.city = address.get(StreetAddressData.CITY)
        self.state = address.get(StreetAddressData.STATE)
        self.code = address.get(StreetAddressData.CODE)
        self.country = address.get(StreetAddressData.COUNTRY)
        def_ = address.get(StreetAddressData.DEFAULT)
        if def_ is not None and java_compare_to(def_, StreetAddressData.DEFAULT) == 0:
            self.isDefault_field = True
        else:
            self.isDefault_field = False
        self.log()
    

    def log(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
            self.logUtil.putF("Created Address: \n" + java_str(self.toHashMap()), self, "log")
    

    @java_hints(id="str")
    def setId(self, id):
        self.id = id
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    @java_hints(value="str")
    def setStreet(self, value):
        self.street = value
    

    @java_hints(value="str")
    def setCity(self, value):
        self.city = value
    

    @java_hints(value="str")
    def setState(self, value):
        self.state = value
    

    @java_hints(value="str")
    def setCode(self, value):
        self.code = value
    

    @java_hints(value="str")
    def setCountry(self, value):
        self.country = value
    

    def getName(self):
        return self.name
    

    def getStreet(self):
        return self.street
    

    def getCity(self):
        return self.city
    

    def getState(self):
        return self.state
    

    def getCode(self):
        return self.code
    

    def getCountry(self):
        return self.country
    

    def getId(self):
        return self.id
    

    def isDefault(self):
        return self.isDefault_field
    

    def isEmpty(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        if self.getName() is None and java_compare_to(self.getName(), EMPTY_STRING) == 0 and self.getStreet() is None and java_compare_to(self.getStreet(), EMPTY_STRING) == 0 and self.getCity() is None and java_compare_to(self.getCity(), EMPTY_STRING) == 0 and self.getState() is None and java_compare_to(self.getState(), EMPTY_STRING) == 0 and self.getCode() is None and java_compare_to(self.getCode(), EMPTY_STRING) == 0 and self.getCountry() is None and java_compare_to(self.getCountry(), EMPTY_STRING) == 0:
            return True
        return False
    

    def isValid(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        if self.getName() is None or java_compare_to(self.getName(), EMPTY_STRING) == 0 or self.getStreet() is None or java_compare_to(self.getStreet(), EMPTY_STRING) == 0 or self.getCity() is None or java_compare_to(self.getCity(), EMPTY_STRING) == 0 or self.getState() is None or java_compare_to(self.getState(), EMPTY_STRING) == 0 or self.getCode() is None or java_compare_to(self.getCode(), EMPTY_STRING) == 0 or self.getCountry() is None or java_compare_to(self.getCountry(), EMPTY_STRING) == 0:
            return False
        return True
    

    def validationInfo(self):
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        stringBuffer = StringMaker()
        stringBuffer.append("Address Failed To Validate - All fields must contain data.<br></br>")
        stringValidationUtil = StringValidationUtil.getInstance()
        if not (stringValidationUtil.isValidRequired(self.getName(), StreetAddressData.MIN, StreetAddressData.MAX)):
            stringBuffer.append("Please enter a valid name")
            stringBuffer.append("<br></br>")
        if not (stringValidationUtil.isValidRequired(self.getStreet(), StreetAddressData.MIN, StreetAddressData.MAX)):
            stringBuffer.append("Please enter a valid street")
            stringBuffer.append("<br></br>")
        if not (stringValidationUtil.isValidRequired(self.getCity(), StreetAddressData.MIN, StreetAddressData.MAX)):
            stringBuffer.append("Please enter a valid city")
            stringBuffer.append("<br></br>")
        if not (stringValidationUtil.isValidRequired(self.getState(), StreetAddressData.MIN, StreetAddressData.MAX)):
            stringBuffer.append("Please enter a valid state")
            stringBuffer.append("<br></br>")
        if not (stringValidationUtil.isValidRequired(self.getCode(), StreetAddressData.MIN, StreetAddressData.MAX)):
            stringBuffer.append("Please enter a valid zipcode")
            stringBuffer.append("<br></br>")
        if not (stringValidationUtil.isValidRequired(self.getCountry(), StreetAddressData.MIN, StreetAddressData.MAX)):
            stringBuffer.append("Please enter a valid country")
            stringBuffer.append("<br></br>")
        return unicode(stringBuffer)
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            node = document.createElement(StreetAddressData.FORM)
            node.appendChild(self.toXmlNode(document))
            return node
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGINGERROR):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, "toValidationInfoNode", e)
            return None
    

    def toHashMap(self):
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(StreetAddressData.ID, self.id)
        hashMap.put(StreetAddressData.NAME, self.name)
        hashMap.put(StreetAddressData.STREET, self.street)
        hashMap.put(StreetAddressData.CITY, self.city)
        hashMap.put(StreetAddressData.STATE, self.state)
        hashMap.put(StreetAddressData.CODE, self.code)
        hashMap.put(StreetAddressData.COUNTRY, self.country)
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        stringUtil = StringUtil.getInstance()
        hashMap = self.toHashMap()
        keySet = hashMap.keySet()
        keyArray = keySet.toArray()
        size = len(keyArray)
        node = document.createElement(StreetAddressData.ADDRESS)
        for i in range(0, size):
            name = keyArray[i]
            value = stringUtil.getNonNull(hashMap.get(name))
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, name, value))
        return node
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


